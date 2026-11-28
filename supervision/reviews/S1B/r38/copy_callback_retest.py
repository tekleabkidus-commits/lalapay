from pathlib import Path
import sys,json,threading,traceback
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import catalog_reconciliation as c
import test_catalog_reconciliation as h
entered=threading.Event();release=threading.Event();stacks=[]
class Key(str):
 def __new__(cls):o=super().__new__(cls,'B-FOREIGN-CLOCK-KEY');o.armed=False;o.calls=0;return o
 def __hash__(self):return hash('status')
 def __eq__(self,other):
  self.calls+=1
  if self.armed:
   self.armed=False
   stacks.extend({'name':x.name,'line':x.lineno,'source':x.line} for x in traceback.extract_stack() if Path(x.filename).name=='catalog_reconciliation.py')
   entered.set();assert release.wait(3),'B public barrier timed out'
  return False
 def __ne__(self,other):return not self.__eq__(other)
p=h.sample();key=Key();clock={key:p['clock']['epoch_id'],'monotonic_ns':p['clock']['monotonic_ns'],'status':p['clock']['status']}
for i in range(256):clock['B-DELETED-'+str(i)]=None
for i in range(256):del clock['B-DELETED-'+str(i)]
p['clock']=clock;assert type(clock) is dict and len(clock)==3;key.armed=True;key.calls=0;out=[]
def assess():
 try:c.assess_catalog(p);out.append('returned')
 except c.CatalogValidationFailure as e:out.append(str(e))
t=threading.Thread(target=assess);t.start()
try:
 t.join(1);blocked=t.is_alive();callback_entered=entered.is_set()
finally:
 release.set();t.join(3)
assert not t.is_alive() and out==['CATALOG_PUBLIC_SCHEMA_INVALID']
assert not blocked and not callback_entered and key.calls==0 and stacks==[]
result={'exact_builtin_dict':True,'valid_clock_field_count':3,'deleted_slots':256,'custom_equality_called_inside_copy':key.calls,'candidate_stack':stacks,'worker_waited_in_foreign_equality_before_schema_rejection':blocked,'final_result':out,'all_workers_finished':True,'scope':'Exact original bounded callback input with repair expectations: rejection before callback, zero equality, empty candidate stack; no I/O or runtime effects'}
(R/'copy-callback-counterexample.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
