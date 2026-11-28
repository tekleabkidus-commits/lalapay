from pathlib import Path
import sys,json,hashlib,copy,threading,itertools
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
from test_watchdog_controller import Seams,data,run,inventory
counts={}
def add(k):counts[k]=counts.get(k,0)+1
# Reentry at pre-observe/action/post-observe across every ordered obligation.
ORDER=['enter-admin-only-teardown','audited-admin-disable-logins-and-terminate-sessions','revoke-all-access','terminate-clients-and-sessions','terminate-native-families','remove-private-leases','remove-encrypted-object-map','destroy-accessible-root','terminate-broker-and-pid-namespace','verify-network-tmpfs-fd-trust-absence','verify-host-residue']
for position,seam in itertools.product(range(11),('before','action','after')):
 s=Seams();c=s.controller();triggered=[]
 for _ in range(position):c.step(orderly=True)
 def reenter(_):
  triggered.append(c.step(orderly=True))
 if seam=='action':s.action_hook=reenter
 else:
  def hook(x):
   if x.reads==position*2+(1 if seam=='before' else 2):reenter(x)
  s.read_hook=hook
 out=c.step(orderly=True);m=data(out);assert len(triggered)==1 and m['progress_blocked'] and 'REENTRANT_CALL' in m['failures']
 expected=position+int(seam!='before')
 assert [json.loads(r)['action'] for r in s.requests]==ORDER[:expected] and m['reported_obligations']==sorted(ORDER[:expected])
 assert len([e for e in m['events'] if e['kind']=='action.reply_reported'])==expected
 for _ in range(3):assert c.step().metadata==out.metadata
 add('swallowed_reentry_positions')
# Queued step and snapshot calls demonstrably wait behind a callback. Release is
# guaranteed by finally and joins are bounded; these are test synchronization,
# not an independent host/watchdog mechanism.
queue_rows=[]
for seam,exc in itertools.product(('before','action','after'),(OSError,KeyboardInterrupt,SystemExit)):
 s=Seams();s.obs['health']['host']='FAILED';entered=threading.Event();release=threading.Event();ready=threading.Barrier(9);finished=[];errors=[];results=[]
 def block():
  entered.set()
  if not release.wait(5):raise AssertionError('bounded test release missing')
  raise exc('controlled uncertainty')
 if seam=='action':s.action_hook=lambda _:block()
 else:
  def rh(x):
   if x.reads==(1 if seam=='before' else 2):block()
  s.read_hook=rh
 c=s.controller()
 def first():
  try:results.append(c.step())
  except BaseException as e:errors.append(type(e).__name__)
 def queued(index):
  try:
   ready.wait(3);results.append(c.snapshot() if index==7 else c.step());finished.append(index)
  except BaseException as e:errors.append(type(e).__name__)
 workers=[threading.Thread(target=queued,args=(i,)) for i in range(8)];lead=threading.Thread(target=first)
 try:
  lead.start();assert entered.wait(2)
  for t in workers:t.start()
  ready.wait(3)
  assert not finished
 finally:
  release.set();lead.join(3)
  for t in workers:
   if t.ident is not None:t.join(3)
 assert all(not t.is_alive() for t in [lead]+workers) and len(finished)==8
 assert errors==([] if exc is OSError else [exc.__name__]),errors
 assert all(data(out)['progress_blocked'] and data(out)['state']=='CLEANUP_PENDING' for out in results)
 assert len(s.requests)==(0 if seam=='before' else 1)
 assert data(c.snapshot())['reported_obligations']==(['revoke-all-access'] if seam=='after' else [])
 queue_rows.append({'seam':seam,'exception':exc.__name__,'workers_finished':9,'queued_steps':7,'queued_snapshots':1,'first_callback_requests':len(s.requests),'propagated':errors});add('queued_callback_cuts')
# Closed inputs: exact original keys checked before copy/equality even for sparse
# dictionaries. Each map is exercised independently with two collision types.
hooks=[]
class Key(str):
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,x):hooks.append('eq');return self is x
class Object:
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,x):hooks.append('eq');return self is x
 def __str__(self):hooks.append('str');return 'FOREIGN'
def nodes(v,path=()):
 yield path,v
 if type(v) is dict:
  for k,x in v.items():yield from nodes(x,path+(k,))
 elif type(v) is list:
  for i,x in enumerate(v):yield from nodes(x,path+(i,))
def replace(v,path,new):
 if not path:return new
 p=v
 for k in path[:-1]:p=p[k]
 p[path[-1]]=new;return v
sources=Seams();originals={'run':sources.run,'inventory':sources.inv,'observation':sources.obs,'reply':{'intent_id':'a'*64,'outcome':'ACK_REPORTED'}}
def exercise(kind,value):
 hooks.clear();s=Seams();s.obs['health']['host']='FAILED'
 if kind in ('run','inventory'):
  try:w.WatchdogController(value if kind=='run' else s.run,value if kind=='inventory' else s.inv)
  except w.WatchdogFailure:pass
  else:raise AssertionError('constructor admitted foreign input')
 else:
  c=w.WatchdogController(s.run,s.inv,observations=(lambda:value) if kind=='observation' else s.read,test_actions=(lambda raw:value) if kind=='reply' else s.act)
  out=c.step();m=data(out);assert m['progress_blocked'] and m['mode']=='FAILURE'
  assert not [e for e in m['events'] if e['kind']==('observation.reported' if kind=='observation' else 'action.reply_reported')]
  assert not s.requests
 assert hooks==[],hooks
for kind,base in originals.items():
 for path,value in list(nodes(base)):
  if type(value) is dict:
   for typ,deletes in itertools.product((Key,Object),(0,16,64,256)):
    keys=[typ('a'),typ('b')] if typ is Key else [typ(),typ()];poison={keys[0]:None,keys[1]:None}
    for i in range(deletes):poison['deleted'+str(i)]=0
    for i in range(deletes):del poison['deleted'+str(i)]
    for k,v in list(value.items())[2:]:poison[k]=v
    exercise(kind,replace(copy.deepcopy(base),path,poison));add('foreign_key_cases')
  elif type(value) is not list:
   exercise(kind,replace(copy.deepcopy(base),path,Object()));add('foreign_scalar_cases')
result={'status':'PASS_NO_EFFECT_CONTROLS','counts':counts,'queue_cases':queue_rows,'all_workers_finished':True,'foreign_callbacks':0,'scope':'Bounded local threads and no-effect adapters only. Blocking callbacks prevent controller/other-thread snapshots; no deadline independence or syscall cancellation inferred.'}
(R/'concurrency-input-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
