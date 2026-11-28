from pathlib import Path
import sys,copy,json,hashlib,ast
from unittest.mock import patch
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import retained_transaction as d
from test_retained_transaction import produced
base=produced(count=1,reports=True)
binding=json.loads(base['files']['pending.jsonl'].splitlines()[1])
base['observations']['file_observations']=[{'report_id':'c'*32,'file':'membership.jsonl','status':'PRESENT_REPORTED','identity':binding['file_identities']['membership.jsonl'],'public_file_sha256':hashlib.sha256(base['files']['membership.jsonl']).hexdigest()}]
base['expectations']=[{'report_id':'d'*32,'file':'membership.jsonl','record_count':1,'tip_sha256':None,'public_file_sha256':None,'independence':'UNKNOWN'}]
def paths(obj,path=()):
 yield path,obj
 if type(obj) is dict:
  for k,v in obj.items():yield from paths(v,path+(k,))
 elif type(obj) is list:
  for i,v in enumerate(obj):yield from paths(v,path+(i,))
def replace(obj,path,new):
 if not path:return new
 p=obj
 for key in path[:-1]:p=p[key]
 p[path[-1]]=new;return obj
hooks=[]
class Key(str):
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,other):hooks.append('eq');return self is other
class Object:
 def __hash__(self):hooks.append('hash');return 1
 def __eq__(self,other):hooks.append('eq');return self is other
 def __str__(self):hooks.append('str');return 'FOREIGN'
 def __len__(self):hooks.append('len');return 0
class ForeignDict(dict):
 def __len__(self):hooks.append('dict_len');return super().__len__()
 def __iter__(self):hooks.append('dict_iter');return super().__iter__()
class ForeignList(list):
 def __len__(self):hooks.append('list_len');return super().__len__()
 def __iter__(self):hooks.append('list_iter');return super().__iter__()
class ForeignBytes(bytes):pass
def denied(value):
 hooks.clear()
 with patch.object(d,'_decode',side_effect=AssertionError('decoder entered before input preflight')):
  try:d.assess_retained(value)
  except d.RetainedInputInvalid as e:assert str(e)=='RETAINED_PUBLIC_INPUT_SCHEMA_OR_BOUND_INVALID'
  else:raise AssertionError('invalid input accepted')
 assert hooks==[],hooks
counts={};map_paths=[]
for path,value in list(paths(base)):
 if type(value) is dict:
  map_paths.append(list(path))
  for keytype in (Key,Object):
   for deletes in (0,16,64,256):
    keys=(keytype('a'),keytype('b')) if keytype is Key else (keytype(),keytype())
    poison={keys[0]:None,keys[1]:None}
    for i in range(deletes):poison['deleted'+str(i)]=0
    for i in range(deletes):del poison['deleted'+str(i)]
    for k,v in list(value.items())[2:]:poison[k]=v
    denied(replace(copy.deepcopy(base),path,poison));counts['foreign_map_keys']=counts.get('foreign_map_keys',0)+1
  denied(replace(copy.deepcopy(base),path,ForeignDict(value)));counts['foreign_containers']=counts.get('foreign_containers',0)+1
 elif type(value) is list:
  denied(replace(copy.deepcopy(base),path,ForeignList(value)));counts['foreign_containers']=counts.get('foreign_containers',0)+1
 else:
  denied(replace(copy.deepcopy(base),path,Object()));counts['foreign_scalar_values']=counts.get('foreign_scalar_values',0)+1
  if type(value) is int:
   denied(replace(copy.deepcopy(base),path,True));counts['boolean_for_integer']=counts.get('boolean_for_integer',0)+1
  if type(value) is bytes:
   for raw in (ForeignBytes(value),bytearray(value)):
    denied(replace(copy.deepcopy(base),path,raw));counts['nonexact_bytes']=counts.get('nonexact_bytes',0)+1
# Container and byte limits fail before decoding even when earlier files are valid.
for name in d.FILES:
 bad=copy.deepcopy(base);bad['files'][name]=b'x'*(8192*(2 if name=='pending.jsonl' else 1 if name=='seen-runs.jsonl' else 64)+1);denied(bad)
counts['oversize_files']=6
def sparse(obj):
 if type(obj) is dict:
  p={str(i):0 for i in range(64)}
  for k in list(p):del p[k]
  for k,v in reversed(list(obj.items())):p[k]=sparse(v)
  return p
 if type(obj) is list:return [sparse(v) for v in obj]
 return obj
original=d.assess_retained(base);alternate=d.assess_retained(sparse(base));assert original==alternate
saved=original.metadata_json
for path,obj in list(paths(base))[::-1]:
 if type(obj) in (dict,list):obj.clear()
assert original.metadata_json==saved and original.metadata_sha256==hashlib.sha256(saved).hexdigest()
for obj in (original,d.RetainedAssessment(b'{}','0'*64),None):
 try:d.execute_retained_assessment(obj)
 except d.RetainedExecutionUnavailable:pass
 else:raise AssertionError('execution authorized')
imports={n.names[0].name if isinstance(n,ast.Import) else n.module for n in ast.parse((R/'candidate-fixture/retained_transaction.py').read_text()).body if isinstance(n,(ast.Import,ast.ImportFrom))}
assert imports=={'dataclasses','hashlib','json'}
result={'status':'PASS','counts':counts,'map_boundaries':map_paths,'foreign_callbacks':0,'invalid_inputs_entered_decoder':0,'sparse_positive_equal':True,'owned_output_after_input_clear':True,'executor_denials':3,'scope':'One accepted synthetic Kernel producer run in memory; input/decoder controls only, no actual scratch or Linux.'}
(R/'independent-input-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
