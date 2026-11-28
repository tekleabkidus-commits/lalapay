from pathlib import Path
import sys,json,hashlib,copy,itertools
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
from test_watchdog_controller import Seams,run,data
ORDER=['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions','revoke-all-access','terminate-clients-and-sessions','terminate-native-families','remove-private-leases','remove-encrypted-object-map','destroy-accessible-root','terminate-broker-and-pid-namespace','verify-network-tmpfs-fd-trust-absence','verify-host-residue']
counts={};details=[]
def add(k):counts[k]=counts.get(k,0)+1
def invariant(out):
 m=data(out);assert out.metadata_sha256==hashlib.sha256(out.metadata).hexdigest() and m['verified_actions']==[]
 assert (out.effect_authority,out.admission_authority,out.cleanup_authority,out.assessment041_authority)==('NONE',)*4 and out.source_adoption=='NOT_ADOPTED' and len(out.missing_integrations)==8
 assert m['durability']=='IN_MEMORY_ONLY' and m['independent_observation']=='NOT_ESTABLISHED'
 return m
def step(c):return invariant(c.step(orderly=True))
# All action positions: ordinary and process-control errors both before and after
# the no-effect adapter has internally produced a report. No error is swallowed
# by the oracle; process-control propagation is counted independently.
for position,action in enumerate(ORDER):
 for cls,produced in itertools.product((OSError,KeyboardInterrupt,SystemExit),(False,True)):
  s=Seams();observed=[]
  def act(raw):
   s.requests.append(raw);reply={'intent_id':hashlib.sha256(raw).hexdigest(),'outcome':'ACK_REPORTED'}
   if len(s.requests)==position+1:
    if produced:s.produced.append(reply)
    raise cls('B_PRIVATE_DIAGNOSTIC_NOT_ECHOED')
   s.produced.append(reply);return reply
  c=w.WatchdogController(s.run,s.inv,observations=s.read,test_actions=act)
  for _ in range(position):step(c)
  before=c.snapshot();prefix=data(before)['events'];raised=None
  try:step(c)
  except BaseException as exc:raised=type(exc)
  assert raised==(None if cls is OSError else cls)
  out=c.snapshot();m=invariant(out);assert m['events'][:len(prefix)]==prefix and before.metadata_sha256==hashlib.sha256(before.metadata).hexdigest()
  assert [json.loads(r)['action'] for r in s.requests]==ORDER[:position+1] and m['reported_obligations']==sorted(ORDER[:position])
  assert len(s.produced)==position+int(produced) and len([e for e in m['events'] if e['kind']=='action.reply_reported'])==position
  assert m['attempted_actions']==sorted(ORDER[:position+1]) and m['progress_blocked']==(position>=2) and 'ACTION_OUTCOME_UNCERTAIN' in m['failures']
  assert 'B_PRIVATE_DIAGNOSTIC_NOT_ECHOED' not in out.metadata.decode()
  if position<2:
   step(c);assert json.loads(s.requests[-1])['action']=='revoke-all-access'
   assert sum(json.loads(r)['action']==action for r in s.requests)==1
  else:
   for _ in range(3):assert c.step(orderly=True).metadata==out.metadata
  add('action_exception_cuts')
# Every observer boundary preceding/following all eleven orderly obligations.
for cut,cls in itertools.product(range(1,23),(OSError,KeyboardInterrupt,SystemExit)):
 s=Seams()
 def read_hook(x):
  if x.reads==cut:raise cls('B_OBSERVER_DIAGNOSTIC')
 s.read_hook=read_hook;c=s.controller();raised=None;last=None
 try:
  for _ in range((cut+1)//2):last=c.step(orderly=True)
 except BaseException as exc:raised=type(exc)
 assert raised==(None if cls is OSError else cls)
 out=c.snapshot();m=invariant(out);completed=cut//2
 assert m['progress_blocked'] and m['reported_obligations']==sorted(ORDER[:completed])
 assert [json.loads(r)['action'] for r in s.requests]==ORDER[:completed]
 assert 'OBSERVATION_UNAVAILABLE_OR_INVALID' in m['failures'] and 'B_OBSERVER_DIAGNOSTIC' not in out.metadata.decode()
 for _ in range(3):assert c.step().metadata==out.metadata
 add('observer_exception_cuts')
# Six independent critical-health fields: all 729 combinations, zero healthy
# or admin decisions unless every report is OK. Health reasons remain distinct.
for statuses in itertools.product(('OK_REPORTED','FAILED','MISSING'),repeat=6):
 s=Seams();s.obs['health']=dict(zip(('supervisor','broker','audit','launcher','host','server'),statuses));c=s.controller();m=step(c)
 bad=[name for name,status in s.obs['health'].items() if status!='OK_REPORTED']
 expected=ORDER[2] if bad else ORDER[0]
 assert json.loads(s.requests[0])['action']==expected and m['mode']==('FAILURE' if bad else 'ORDERLY')
 assert set(m['failures'])=={'HEALTH_'+name.upper()+'_'+s.obs['health'][name] for name in bad}
 add('complete_health_matrix')
# Original start and deadline are compared exactly at each of the 22 observation
# boundaries. A regressed/missing/failed clock and epoch substitution also switch
# to failure without lengthening the run or authorizing another admin obligation.
for cut,kind in itertools.product(range(1,23),('start-minus-one','deadline-minus-one','deadline','deadline-plus-one','epoch','missing','failed')):
 s=Seams()
 def clock_cut(x):
  if x.reads!=cut:return
  if kind=='epoch':x.obs['clock']['epoch_id']='f'*32
  elif kind in ('missing','failed'):x.obs['clock']={'status':kind.upper(),'epoch_id':None,'monotonic_ns':None}
  else:x.obs['clock']['monotonic_ns']={'start-minus-one':x.run['started_monotonic_ns']-1,'deadline-minus-one':x.run['deadline_monotonic_ns']-1,'deadline':x.run['deadline_monotonic_ns'],'deadline-plus-one':x.run['deadline_monotonic_ns']+1}[kind]
 s.read_hook=clock_cut;c=s.controller()
 for _ in range((cut+1)//2):m=step(c)
 assert m['original_run']==run()
 assert m['mode']==('ORDERLY' if kind=='deadline-minus-one' else 'FAILURE')
 assert not m['progress_blocked']
 if kind!='deadline-minus-one':
  before=list(s.requests);step(c)
  if len(s.requests)>len(before):assert json.loads(s.requests[-1])['action'] not in ORDER[:2]
 add('clock_boundary_matrix')
# Every possible presence/absence subset of all thirteen one-target families:
# all nine common obligations advance only as supplied, never as verified, and
# a declared absent identity never appears in a present-target callback list.
for bits in itertools.product((False,True),repeat=13):
 s=Seams();s.obs['health']['host']='FAILED';absent=set()
 for i,(row,is_absent) in enumerate(zip(s.obs['resources'],bits)):
  if is_absent:row.update(status='ABSENT_REPORTED',absence_evidence_id=f'{90000+i:032x}');absent.add(row['resource_id'])
 c=s.controller()
 for _ in range(9):m=invariant(c.step())
 assert m['all_obligations_reported'] and m['reported_obligations']==sorted(ORDER[2:]) and m['state']=='CLEANUP_PENDING'
 for raw in s.requests:
  req=json.loads(raw);assert not ({x['resource_id'] for x in req['present_targets']} & absent)
  assert all(x['resource_id'] in absent and x['absence_evidence_id'] is not None and x['identity_evidence_id'] is not None for x in req['absence_reports'])
 add('all_family_presence_absence_subsets')
result={'status':'PASS_NO_EFFECT_INDEPENDENT_CONTROLS','counts':counts,'action_order_oracle':ORDER,'scope':'Frozen controller only; reports never verify actions, no actual host enforcement, signal, resource or private material.'}
(R/'action-observation-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
