from pathlib import Path
import sys,json,copy,itertools
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_journal as j
from test_watchdog_journal import Fixture,binding,first_request,digest
from test_watchdog_controller import run,inventory,data
hooks=[]
class Key(str):
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,x):hooks.append('eq');return self is x
class Object:
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,x):hooks.append('eq');return self is x
 def __str__(self):hooks.append('str');return 'FOREIGN'
raw=first_request();bases={'composition':binding(),'clock':{'epoch_id':run()['clock_epoch_id'],'monotonic_ns':200000000000,'unix_ms':1100000},'append_reply':{'composition_id':'a'*32,'journal_id':'b'*32,'journal_sequence':1,'record_sha256':'c'*64,'outcome':'APPEND_ACK_REPORTED'},'action_reply':{'intent_id':digest(raw),'outcome':'ACK_REPORTED'}}
counts={'foreign_key_cases':0,'foreign_value_cases':0};boundaries=[]
def denied(kind,value):
 f=Fixture().failure();hooks.clear()
 if kind=='composition':
  try:j.WatchdogIntentJournal(run(),inventory(),value)
  except j.WatchdogJournalFailure:pass
  else:raise AssertionError('foreign composition admitted')
 else:
  if kind=='clock':f.journal._clock_callback=lambda:value
  elif kind=='append_reply':f.journal._append_callback=lambda line:value
  else:f.action_hook=lambda *_:value
  f.controller.step();state=data(f.journal.snapshot());assert state['disabled'] and not data(f.controller.snapshot())['reported_obligations']
  assert not [e for e in state['events'] if e['kind']=={'clock':'clock.reported','append_reply':'append.reply_received','action_reply':'action.reply_received'}[kind]]
  assert len(f.actions)==int(kind=='action_reply')
 assert hooks==[],hooks
for kind,base in bases.items():
 for typ,deletes in itertools.product((Key,Object),(0,16,64,256)):
  keys=[typ('a'),typ('b')] if typ is Key else [typ(),typ()];poison={keys[0]:None,keys[1]:None}
  for i in range(deletes):poison['deleted'+str(i)]=0
  for i in range(deletes):del poison['deleted'+str(i)]
  for k,v in list(base.items())[2:]:poison[k]=v
  denied(kind,poison);counts['foreign_key_cases']+=1
 for key in base:
  value=copy.deepcopy(base);value[key]=Object();denied(kind,value);counts['foreign_value_cases']+=1
 boundaries.append(kind)
result={'status':'PASS','counts':counts,'new_boundary_maps':boundaries,'foreign_hooks':0,'scope':'Exact builtin preflight at new composition/clock/append/action interfaces; no effect or authority.'}
(R/'foreign-boundary-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
