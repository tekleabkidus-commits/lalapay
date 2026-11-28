from pathlib import Path
import sys,json,copy,hashlib,builtins,ast
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import catalog_reconciliation as c
import test_catalog_reconciliation as h
def dictionaries(value,path=()):
 if type(value) is dict:
  yield path,value
  for key,item in value.items():yield from dictionaries(item,path+(key,))
 elif type(value) is list:
  for i,item in enumerate(value):yield from dictionaries(item,path+(i,))
def node(value,path):
 for key in path:value=value[key]
 return value
def replace(value,path,replacement):
 if path:node(value,path[:-1])[path[-1]]=replacement;return value
 return replacement
def sparse(value,n):
 for i in range(n):value['B-DELETE-'+str(i)]=None
 for i in range(n):del value['B-DELETE-'+str(i)]
 return value
class Hooks:
 def __hash__(self):self.calls['hash']+=1;return hash(self.collision)
 def __eq__(self,other):self.calls['eq']+=1;return False
 def __ne__(self,other):self.calls['ne']+=1;return True
 def __str__(self):self.calls['str']+=1;return 'B-FOREIGN'
 def __repr__(self):self.calls['repr']+=1;return 'B-FOREIGN'
class StringKey(Hooks,str):
 def __new__(cls):return str.__new__(cls,'B-FOREIGN')
class IntKey(Hooks,int):
 def __new__(cls):return int.__new__(cls,991)
class ObjectKey(Hooks):pass
def foreign(kind,collision):
 key=kind();key.calls=dict.fromkeys(('hash','eq','ne','str','repr'),0);key.collision=collision;return key
def rejected(p):
 try:c.assess_catalog(p)
 except c.CatalogValidationFailure as e:assert str(e)=='CATALOG_PUBLIC_SCHEMA_INVALID';return
 raise AssertionError('Unexpected returned assessment')
paths=list(dictionaries(h.sample()));assert len(paths)==9;foreign_cases=[];positives=[];plain_wrong=[]
for path,source in paths:
 fields=list(source)
 for pos,field in enumerate(fields):
  for kind in (StringKey,IntKey,ObjectKey):
   for deleted in (0,256):
    p=h.sample();current=node(p,path);key=foreign(kind,fields[(pos+1)%len(fields)])
    replacement=sparse({(key if name==field else name):value for name,value in current.items()},deleted);p=replace(p,path,replacement)
    key.calls=dict.fromkeys(key.calls,0);rejected(p);assert not any(key.calls.values())
    foreign_cases.append({'path':list(path),'position':pos,'kind':kind.__name__,'deleted_slots':deleted,'calls':key.calls.copy(),'rejected':True})
  p=h.sample();current=node(p,path);replacement={('B-UNEXPECTED-PLAIN-KEY' if name==field else name):value for name,value in current.items()};p=replace(p,path,sparse(replacement,256));rejected(p);plain_wrong.append({'path':list(path),'field':field,'rejected':True})
  for plane in ('local','ci'):
   p=h.sample();p['plane']=plane;expected=copy.deepcopy(p);current=node(p,path);order=fields[pos:]+fields[:pos];p=replace(p,path,sparse({k:current[k] for k in order},256));result=c.assess_catalog(p)
   assert json.loads(result.metadata_json)==expected and result.metadata_sha256==hashlib.sha256(result.metadata_json).hexdigest()
   before=(result.metadata_json,result.metadata_sha256,result.discrepancies);node(p,path).clear();p.clear()
   assert (result.metadata_json,result.metadata_sha256,result.discrepancies)==before and json.loads(result.metadata_json)==expected
   assert (result.status,result.tail_completeness,result.effect_authority,result.admission_authority,result.source_adoption)==('CLEANUP_PENDING','NOT_PROVEN','NONE','NONE','NOT_ADOPTED') and len(result.open_requirements)==8
   positives.append({'path':list(path),'rotation':pos,'plane':plane,'sparse_slots':256,'owned_result_after_input_clear':True})
original=json.loads((R/'dictionary-copy-probe-results.json').read_text());assert len(original)==36 and all(x['custom_equality_calls']==0 and x['outcome']=='rejected' for x in original)
calls=[]
def deny(*args,**kwargs):calls.append('read');raise AssertionError('Unexpected supplied-reference read')
originals=(builtins.open,Path.open,Path.read_bytes,Path.read_text);builtins.open=Path.open=Path.read_bytes=Path.read_text=deny
try:
 valid=c.assess_catalog(h.sample());denials=0
 for value in (valid,c.CatalogAssessment(b'{}','0'*64,(),effect_authority='FORGED'),None):
  try:c.execute_catalog_recovery(value)
  except c.CatalogExecutionUnavailable:denials+=1
 assert denials==3 and calls==[]
finally:builtins.open,Path.open,Path.read_bytes,Path.read_text=originals
imports=[]
for entry in ast.walk(ast.parse((R/'candidate-fixture/catalog_reconciliation.py').read_text())):
 if isinstance(entry,ast.Import):imports.extend(x.name for x in entry.names)
 if isinstance(entry,ast.ImportFrom):imports.append(entry.module)
assert set(imports)=={'dataclasses','hashlib','json'}
slots=sum(len(d) for _,d in paths);assert slots==57 and len(foreign_cases)==342 and len(positives)==114 and len(plain_wrong)==57
output={'dictionary_boundaries':9,'all_key_positions':slots,'foreign_key_cases':foreign_cases,'plain_wrong_field_cases':plain_wrong,'sparse_builtin_owned_results':positives,'exact_original36_zero_callbacks_and_rejected':True,'guarded_reference_reads':calls,'executor_denials':denials,'imports':imports,'scope':'Stable public builtin inputs only; does not claim a transactional snapshot under caller concurrency or actual observation/authority.'}
(R/'independent-controls-results.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8');print(json.dumps({'key_positions':slots,'foreign_cases':len(foreign_cases),'foreign_hooks':0,'wrong_plain_fields':len(plain_wrong),'sparse_builtin_owned_positive_cases':len(positives),'reads':calls,'executor_denials':denials},indent=2))
