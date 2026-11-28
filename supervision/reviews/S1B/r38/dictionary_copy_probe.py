from pathlib import Path
import sys,json
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
import catalog_reconciliation as c
import test_catalog_reconciliation as h
class Key(str):
 def __new__(cls,collision):o=super().__new__(cls,'B-FOREIGN-KEY');o.collision=collision;o.calls=0;return o
 def __hash__(self):return hash(self.collision)
 def __eq__(self,other):self.calls+=1;return False
 def __ne__(self,other):self.calls+=1;return True
def dictionaries(value,path=()):
 if type(value) is dict:
  yield path,value
  for key,item in value.items():yield from dictionaries(item,path+(key,))
 elif type(value) is list:
  for i,item in enumerate(value):yield from dictionaries(item,path+(i,))
results=[]
for path,source in dictionaries(h.sample()):
 fields=list(source)
 for deleted in (0,16,64,256):
  p=h.sample();parent=p
  for item in path:parent=parent[item]
  collision=fields[-1];replaced=fields[0];value=parent.pop(replaced);key=Key(collision)
  # Put the colliding foreign key first, so rebuilding the sparse table may
  # consult it while subsequently inserting the remaining legitimate key.
  replacement={key:value,**parent}
  for i in range(deleted):replacement['B-DELETED-'+str(i)]=None
  for i in range(deleted):del replacement['B-DELETED-'+str(i)]
  if path:
   node=p
   for item in path[:-1]:node=node[item]
   node[path[-1]]=replacement
  else:p=replacement
  key.calls=0
  try:c.assess_catalog(p);outcome='accepted'
  except c.CatalogValidationFailure:outcome='rejected'
  results.append({'path':list(path),'deleted_slots':deleted,'custom_equality_calls':key.calls,'outcome':outcome})
(R/'dictionary-copy-probe-results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8');print(json.dumps({'cases':len(results),'cases_executing_custom_equality':sum(x['custom_equality_calls']>0 for x in results),'maximum_calls':max(x['custom_equality_calls'] for x in results)},indent=2))
