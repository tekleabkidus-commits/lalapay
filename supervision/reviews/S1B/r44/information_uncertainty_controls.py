from pathlib import Path
import sys,json,copy,hashlib,itertools,threading
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import watchdog_controller as w
import watchdog_journal as j
from test_watchdog_journal import Fixture,binding,first_request
from test_watchdog_controller import inventory,run,data
canon=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii');sha=lambda raw:hashlib.sha256(raw).hexdigest()
counts={};sizes=[]
def add(k):counts[k]=counts.get(k,0)+1
# 256 exact declarations with every absence field retained, including a nearly
# all-absent callback. An action receives exactly the bytes retained in each row.
for plane,nabsent in itertools.product(('local','ci'),(0,1,128,255)):
 inv={name:[] for name in w.FAMILIES};many=inventory(64)
 for family in ('broker-process','client-processes','database-sessions','broker-channels-and-fds'):inv[family]=many[family]
 f=Fixture(plane,inv).failure()
 for i,row in enumerate(f.seams.obs['resources'][:nabsent]):row.update(status='ABSENT_REPORTED',absence_evidence_id=f'{90000+i:032x}')
 f.controller.step();assert len(f.actions)==1 and len(f.memory.retained)==2
 raw=f.actions[0];req=json.loads(raw);assert len(req['present_targets'])==256-nabsent and len(req['absence_reports'])==nabsent
 for record in f.memory.retained:
  value=json.loads(record);assert canon(value['original_request'])==raw and value['original_request_bytes']==len(raw) and value['producer_intent_id']==sha(raw) and len(record)<=135168
 sizes.append({'plane':plane,'absent':nabsent,'request_bytes':len(raw),'record_bytes':[len(r) for r in f.memory.retained]});add('full_256_target_preservation')
 # Derived boundaries are tested with the exact valid input, without truncation.
 for boundary in ('request','intent_record','outcome_record'):
  g=Fixture(plane,inv).failure();g.seams.obs=copy.deepcopy(f.seams.obs)
  attr='MAX_REQUEST' if boundary=='request' else 'MAX_RECORD';limit=len(raw)-1 if boundary=='request' else len(f.memory.retained[0 if boundary=='intent_record' else 1])-1
  with patch.object(j,attr,limit):g.controller.step()
  state=data(g.journal.snapshot());assert state['disabled']
  expected=int(boundary=='outcome_record');assert len(g.actions)==len(g.memory.calls)==expected
  assert data(g.controller.snapshot())['reported_obligations']==[];add('lossless_bound_denials')
# Schema and information-preserving closed-field rejection: mutate every scalar
# in the canonical real request and selected structural/order/coverage boundaries.
base=json.loads(first_request())
def nodes(obj,path=()):
 yield path,obj
 if type(obj) is dict:
  for key,value in obj.items():yield from nodes(value,path+(key,))
 elif type(obj) is list:
  for i,value in enumerate(obj):yield from nodes(value,path+(i,))
def replace(obj,path,new):
 if not path:return new
 p=obj
 for k in path[:-1]:p=p[k]
 p[path[-1]]=new;return obj
for path,value in nodes(base):
 if type(value) in (dict,list):continue
 changed=replace(copy.deepcopy(base),path,False if value is None else None)
 f=Fixture()
 try:f.journal.sink()(canon(changed))
 except j.WatchdogJournalFailure:pass
 else:raise AssertionError(('scalar accepted',path))
 assert f.memory.calls==f.actions==[] and f.clock_calls==0;add('every_request_scalar_invalid')
variants=[]
for mutation in ('reverse','missing','duplicate','orphan','absent_without_ref','wrong_family','bad_registration','unknown_key'):
 p=copy.deepcopy(base)
 if mutation=='reverse':p['present_targets'].reverse()
 elif mutation=='missing':p['present_targets'].pop()
 elif mutation=='duplicate':p['present_targets'].append(copy.deepcopy(p['present_targets'][0]))
 elif mutation=='orphan':p['present_targets'][0]['resource_id']='f'*32
 elif mutation=='absent_without_ref':p['absence_reports'].append(p['present_targets'].pop())
 elif mutation=='wrong_family':p['present_targets'][0]['family']='host-residue'
 elif mutation=='bad_registration':p['present_targets'][0]['registration_evidence_id']='f'*32
 else:p['present_targets'][0]['extra']='B_SENTINEL'
 variants.append(canon(p))
raw=canon(base);variants.extend([raw+b'\n',b' '+raw,raw.replace(b'"scope":',b'"scope":0,"scope":',1),b'NaN',b'\xff',b'['*1200+b']'*1200,b'1'*5000,b'x'*131073])
for raw in variants:
 f=Fixture()
 try:f.journal.sink()(raw)
 except j.WatchdogJournalFailure:pass
 else:raise AssertionError('malformed raw accepted')
 assert f.actions==f.memory.calls==[] and f.clock_calls==0 and 'B_SENTINEL' not in f.journal.snapshot().metadata.decode();add('structure_and_raw_denials')
# Preserve the original process-control exception if outcome recording fails
# with a different control exception, at either pre/post outcome-clock or append.
for control,secondary,seam in itertools.product((KeyboardInterrupt,SystemExit),(OSError,KeyboardInterrupt,SystemExit),('clock3','append_before','append_after','clock4')):
 f=Fixture().failure()
 def action(x,raw):raise control('ORIGINAL_PRIVATE')
 f.action_hook=action
 if seam.startswith('clock'):
  def fail(x):
   if x.clock_calls==int(seam[-1]):raise secondary('SECONDARY_PRIVATE')
  f.clock_hook=fail
 else:
  def fail(mem,arg):
   if len(mem.calls)==2:raise secondary('SECONDARY_PRIVATE')
  if seam=='append_before':f.memory.hook=fail
  else:f.memory.after=fail
 raised=None
 try:f.controller.step()
 except BaseException as exc:raised=type(exc)
 assert raised is control
 state=data(f.journal.snapshot());assert state['disabled'] and {'OUTCOME_RECORD_UNCERTAIN','JOURNAL_FAILED_OR_UNCERTAIN'}<=set(state['failures'])
 assert len(f.actions)==1 and data(f.controller.snapshot())['reported_obligations']==[]
 assert any(e['kind']=='action.exception_observed' and e['data']['exception_class']=='PROCESS_CONTROL_EXCEPTION' for e in state['events'])
 assert 'ORIGINAL_PRIVATE' not in json.dumps(state) and 'SECONDARY_PRIVATE' not in json.dumps(state);add('double_failure_control_priority')
# Queued direct sink calls and a journal snapshot cannot bypass the blocked
# first callback. Guaranteed release; no new sink identity or duplicate action.
queue=[]
for seam in ('intent','action','outcome'):
 f=Fixture().failure();raw=first_request();entered=threading.Event();release=threading.Event();finished=threading.Event();results=[];errors=[]
 def block():
  entered.set()
  if not release.wait(5):raise AssertionError('release missing')
  raise OSError('bounded test failure')
 if seam=='action':f.action_hook=lambda *_:block()
 else:
  def hook(mem,arg):
   if len(mem.calls)==(1 if seam=='intent' else 2):block()
  f.memory.hook=hook
 def first():results.append(f.controller.step())
 def queued():
  try:f.journal.sink()(raw)
  except j.WatchdogJournalFailure:errors.append('DISABLED')
  finally:finished.set()
 workers=[threading.Thread(target=first),threading.Thread(target=queued)];snapshot=[];reader=threading.Thread(target=lambda:snapshot.append(f.journal.snapshot()))
 try:
  workers[0].start();assert entered.wait(2);workers[1].start();reader.start();assert not finished.wait(.03) and not snapshot
 finally:
  release.set()
  for t in workers+[reader]:
   if t.ident is not None:t.join(3)
 assert all(not t.is_alive() for t in workers+[reader]) and errors==['DISABLED'] and len(snapshot)==1 and len(results)==1
 assert len(f.actions)==int(seam!='intent') and data(snapshot[0])['disabled'] and data(f.controller.snapshot())['reported_obligations']==[]
 queue.append({'seam':seam,'threads_finished':3,'action_calls':len(f.actions),'append_calls':len(f.memory.calls)});add('blocked_sink_and_snapshot_cases')
result={'status':'PASS_INFORMATION_AND_UNCERTAINTY_CONTROLS','counts':counts,'maximum_request_examples':sizes,'queue_cases':queue,'all_threads_finished':True,'scope':'Synthetic public metadata, exact unchanged043 controller and no-effect memory callbacks. No actual writer, host timing or resource effect.'}
(R/'information-uncertainty-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
