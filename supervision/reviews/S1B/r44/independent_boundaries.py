from pathlib import Path
import sys,json,hashlib,copy,itertools
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_journal as j
import watchdog_controller as w
from test_watchdog_controller import run,inventory,observation
canon=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
sha=lambda raw:hashlib.sha256(raw).hexdigest()
ORDER=['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions','revoke-all-access','terminate-clients-and-sessions','terminate-native-families','remove-private-leases','remove-encrypted-object-map','destroy-accessible-root','terminate-broker-and-pid-namespace','verify-network-tmpfs-fd-trust-absence','verify-host-residue']
counts={}
def add(k):counts[k]=counts.get(k,0)+1
class Harness:
 def __init__(self,plane='local',registered=None):
  self.run=run(plane);self.inv=registered or inventory();self.obs=observation(self.run,self.inv)
  self.comp={'composition_id':'c'*32,'journal_id':'d'*32,'controller_code_sha256':'e'*64,'composition_profile_sha256':'f'*64}
  self.time={'epoch_id':self.run['clock_epoch_id'],'monotonic_ns':200000000000,'unix_ms':1100000}
  self.appends=[];self.retained=[];self.append_produced=[];self.actions=[];self.action_produced=[];self.clocks=0;self.trace=[]
  self.before_append=None;self.after_append=None;self.action_hook=None;self.clock_hook=None
  self.j=j.WatchdogIntentJournal(self.run,self.inv,self.comp,test_append=self.append,test_action=self.act,clock=self.clock)
  self.c=w.WatchdogController(self.run,self.inv,observations=lambda:copy.deepcopy(self.obs),test_actions=self.j.sink())
 def clock(self):
  self.clocks+=1;self.trace.append(('clock',self.clocks))
  if self.clock_hook:self.clock_hook(self)
  return self.time.copy()
 def append(self,raw):
  self.appends.append(raw);self.trace.append(('append',len(self.appends)))
  if self.before_append:self.before_append(self,raw)
  self.retained.append(raw);record=json.loads(raw)
  ack={'composition_id':self.comp['composition_id'],'journal_id':self.comp['journal_id'],'journal_sequence':record['journal_sequence'],'record_sha256':sha(raw),'outcome':'APPEND_ACK_REPORTED'}
  self.append_produced.append(copy.deepcopy(ack))
  if self.after_append:self.after_append(self,ack)
  self.trace.append(('append_return',len(self.appends)));return ack
 def act(self,raw):
  self.actions.append(raw);self.trace.append(('action',len(self.actions)))
  if self.action_hook:return self.action_hook(self,raw)
  reply={'intent_id':sha(raw),'outcome':'ACK_REPORTED'};self.action_produced.append(reply);return reply
def state(h):
 s=h.j.snapshot();v=json.loads(s.metadata);c=json.loads(h.c.snapshot().metadata)
 assert sha(s.metadata)==s.metadata_sha256 and v['state']=='CLEANUP_PENDING' and v['verified_actions']==c['verified_actions']==[]
 assert s.source_adoption=='NOT_ADOPTED' and (s.effect_authority,s.admission_authority,s.cleanup_authority,s.assessment041_authority)==('NONE',)*4 and len(s.missing_integrations)==8
 return v,c
baselines=[]
for plane,orderly in itertools.product(('local','ci'),(False,True)):
 h=Harness(plane)
 if not orderly:h.obs['health']['host']='FAILED'
 expected=ORDER if orderly else ORDER[2:]
 for _ in expected:h.c.step(orderly=orderly)
 v,c=state(h);assert not v['disabled'] and c['all_obligations_reported'] and len(h.retained)==2*len(expected)
 assert [json.loads(raw)['action'] for raw in h.actions]==expected
 for index,raw in enumerate(h.actions):
  req=json.loads(raw);intent=sha(raw);reply={'intent_id':intent,'outcome':'ACK_REPORTED'}
  for which,kind in enumerate(('BEFORE_ACTION_INTENT','ACTION_OUTCOME_REPORTED')):
   n=index*2+which+1
   envelope={'schema_version':1,'scope':'INERT_WATCHDOG_INTENT_JOURNAL_NO_DURABILITY_OR_EFFECT_AUTHORITY','composition':h.comp,'journal_sequence':n,'producer_intent_id':intent,'original_request_bytes':len(raw),'original_request':req,'record_kind':kind,'action_outcome':None if which==0 else {'status':'CALLBACK_REPLY_RECEIVED','reply':reply,'exception_class':None},'reported_clock':h.time,'deadline_relation':'BEFORE_ORIGINAL_DEADLINE','actor_authority':'UNAVAILABLE','durability':'NOT_ESTABLISHED','effect_authority':'NONE'}
   assert h.retained[n-1]==canon(envelope)+b'\n' and canon(envelope['original_request'])==raw
  expected_trace=[('clock',4*index+1),('append',2*index+1),('append_return',2*index+1),('clock',4*index+2),('action',index+1),('clock',4*index+3),('append',2*index+2),('append_return',2*index+2),('clock',4*index+4)]
  assert h.trace[index*9:(index+1)*9]==expected_trace
 baselines.append({'plane':plane,'orderly':orderly,'actions':len(expected),'records':len(h.retained),'exact_envelope_and_trace':True});add('exact_positive_compositions')
# Every append position in the full orderly route, before/after retention and
# internally produced replies, across ordinary/process-control exceptions.
for pos,after,cls in itertools.product(range(1,23),(False,True),(OSError,KeyboardInterrupt,SystemExit)):
 h=Harness()
 def cut(x,arg):
  if len(x.appends)==pos:raise cls('private diagnostic not retained')
 if after:h.after_append=cut
 else:h.before_append=cut
 for _ in range((pos-1)//2):h.c.step(orderly=True)
 raised=None
 try:h.c.step(orderly=True)
 except BaseException as exc:raised=type(exc)
 assert raised==(None if cls is OSError else cls)
 v,c=state(h);assert v['disabled'] and v['journal_sequence']==pos and len(h.appends)==pos and len(h.retained)==pos-1+int(after)
 assert len(h.append_produced)==pos-1+int(after) and len([e for e in v['events'] if e['kind']=='append.reply_received'])==pos-1
 assert len(h.actions)==pos//2 and len(c['reported_obligations'])==(pos-1)//2
 frozen=h.j.snapshot().metadata;h.c.step(orderly=True);assert len(h.appends)==pos and len(h.actions)==pos//2 and h.j.snapshot().metadata==frozen
 assert 'private diagnostic' not in frozen.decode();add('all_append_exception_cuts')
# Validly shaped but wrong/partial/failed append reports at every position.
for pos,field in itertools.product(range(1,23),('composition_id','journal_id','journal_sequence','record_sha256','PARTIAL_REPORTED','FAILED_REPORTED')):
 h=Harness()
 def corrupt(x,ack):
  if len(x.appends)!=pos:return
  if field in ('PARTIAL_REPORTED','FAILED_REPORTED'):ack['outcome']=field
  elif field=='journal_sequence':ack[field]+=1
  else:ack[field]='0'*len(ack[field])
 h.after_append=corrupt
 for _ in range((pos+1)//2):h.c.step(orderly=True)
 v,c=state(h);assert v['disabled'] and len(h.actions)==pos//2 and len(c['reported_obligations'])==(pos-1)//2
 assert len([e for e in v['events'] if e['kind']=='append.reply_received'])==pos-1+int(field.endswith('_REPORTED'))
 assert len(h.retained)==pos;add('all_append_report_cuts')
# All44 pre/post clock positions: original wall and monotonic lower bounds and
# regressions cannot reach the next effect; the late cases retain prior actions.
for cut,kind in itertools.product(range(1,45),('wall_before_start','mono_before_start','epoch','wall_regression','mono_regression')):
 h=Harness()
 def clock_cut(x):
  if x.clocks!=cut:return
  if kind=='wall_before_start':x.time['unix_ms']=x.run['started_unix_ms']-1
  elif kind=='mono_before_start':x.time['monotonic_ns']=x.run['started_monotonic_ns']-1
  elif kind=='epoch':x.time['epoch_id']='f'*32
  elif kind=='wall_regression':x.time['unix_ms']=x.run['started_unix_ms']-1 if cut==1 else x.time['unix_ms']-1
  else:x.time['monotonic_ns']=x.run['started_monotonic_ns']-1 if cut==1 else x.time['monotonic_ns']-1
 h.clock_hook=clock_cut
 for _ in range((cut+3)//4):h.c.step(orderly=True)
 v,c=state(h);complete=(cut-1)//4;boundary=(cut-1)%4
 assert v['disabled'] and len(h.actions)==complete+int(boundary>=2) and len(c['reported_obligations'])==complete
 assert len(h.appends)==complete*2+(0 if boundary==0 else 1 if boundary in (1,2) else 2)
 assert v['journal_sequence']==complete*2+(1 if boundary<2 else 2)
 add('all_clock_binding_cuts')
# Both distinct admin obligations: post-intent at/after deadline withholds that
# action. Expired common cleanup records remain labeled without renewing a run.
for action_index,delta in itertools.product((0,1),(-1,0,1)):
 h=Harness()
 for _ in range(action_index):h.c.step(orderly=True)
 def deadline(x):
  if x.clocks==action_index*4+2:x.time['monotonic_ns']=x.run['deadline_monotonic_ns']+delta
 h.clock_hook=deadline;h.c.step(orderly=True);v,c=state(h)
 assert len(h.actions)==action_index+int(delta<0) and v['disabled']==(delta>=0)
 if delta>=0:assert 'ADMIN_ORIGINAL_DEADLINE_REACHED' in v['failures'] and len(h.retained)==action_index*2+1
 add('both_admin_deadline_edges')
for plane in ('local','ci'):
 h=Harness(plane);h.obs['clock']['monotonic_ns']=h.time['monotonic_ns']=h.run['deadline_monotonic_ns'];h.time['unix_ms']=h.run['expires_at_unix_ms']
 for _ in range(9):h.c.step()
 v,c=state(h);assert not v['disabled'] and c['all_obligations_reported'] and all(json.loads(raw)['deadline_relation']=='AT_OR_AFTER_ORIGINAL_DEADLINE' for raw in h.retained) and v['original_run']==run(plane);add('expired_common_recording')
result={'status':'PASS_NO_EFFECT_BOUNDARY_CONTROLS','counts':counts,'exact_baselines':baselines,'scope':'Actual unchanged043 core with explicit memory callbacks. Retained/produced/received facts separate; no actual append/fsync/host/resource action.'}
(R/'independent-boundary-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
