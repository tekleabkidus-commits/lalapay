from pathlib import Path
import sys,json,hashlib,random,itertools
from dataclasses import asdict,replace
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from test_composition_profile import CompositionTests
from composition_profile import prepare_composition,CompositionFailure,UnavailableCompositionRuntime,PreparedComposition,BrokerIdentity,PolicyPin
from precheck import FixtureExecutionDisabled
from protocol import Principal
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
def inputs(plane='ci'):return CompositionTests().inputs(plane)
def source(i):return {k:asdict(v) if k in {'run','native','catalog','broker'} else [asdict(x) for x in v] for k,v in i.items()}
def normalized(i):
 data=json.loads(json.dumps(source(i)))
 for component,key,sort_key in [('run','launches','consumer'),('native','launches','consumer'),('native','resources','resource_id'),('catalog','launches','consumer'),('catalog','resources','resource_id')]:data[component][key].sort(key=lambda x:x[sort_key])
 data['principals'].sort(key=lambda x:x['consumer']);data['policies'].sort(key=lambda x:x['consumer']);return data
def denied(i):
 try:prepare_composition(**i);raise AssertionError('incompatible metadata accepted')
 except CompositionFailure as e:assert str(e)=='COMPOSITION_METADATA_INVALID'
positive=[];permutations=[]
for plane in ('local','ci'):
 i=inputs(plane);before=json.dumps(source(i),sort_keys=True);result=prepare_composition(**i);data=json.loads(result.metadata)
 assert {k:data[k] for k in i}==normalized(i) and before==json.dumps(source(i),sort_keys=True)
 assert type(result.metadata)is bytes and hashlib.sha256(result.metadata).hexdigest()==result.metadata_sha256
 assert data['qualification_state']=='NOT_GRANTED' and data['runtime_state']=='UNAVAILABLE_NOT_CREATED'
 (R/('profile-'+plane+'.json')).write_bytes(result.metadata)
 positive.append({'plane':plane,'bytes':len(result.metadata),'sha256':result.metadata_sha256,'all_declared_fields_preserved':True,'inputs_unchanged':True,'resource_count':len(data['catalog']['resources'])})
 for seed in range(32):
  rng=random.Random(seed);j=inputs(plane)
  def shuffle(xs):xs=list(xs);rng.shuffle(xs);return tuple(xs)
  j['run']=replace(j['run'],launches=shuffle(j['run'].launches))
  j['native']=replace(j['native'],launches=shuffle(j['native'].launches),resources=shuffle(j['native'].resources))
  j['catalog']=replace(j['catalog'],launches=shuffle(j['catalog'].launches),resources=shuffle(j['catalog'].resources))
  j['principals']=shuffle(j['principals']);j['policies']=shuffle(j['policies'])
  assert prepare_composition(**j)==result;permutations.append({'plane':plane,'seed':seed,'identical_fingerprint_and_bytes':True})
dump('positive-lossless-controls.json',positive);dump('inventory-order-controls.json',permutations)
joins=[]
for component in ('run','native','catalog'):
 i=inputs();i[component]=inputs('local')[component];i[component].validate();denied(i);joins.append({'component':component,'case':'individually_valid_wrong_plane','denied':True})
for component in ('native','catalog'):
 for field,value in [('launcher_pid',4300),('launcher_start_ticks',99)]:
  i=inputs();i[component]=replace(i[component],**{field:value});i[component].validate();denied(i);joins.append({'component':component,'case':field,'denied':True})
for perm in itertools.permutations(range(3)):
 if perm==(0,1,2):continue
 i=inputs();c=i['catalog'];ids=[x.launch_id for x in c.launches];i['catalog']=replace(c,launches=tuple(replace(x,launch_id=ids[perm[k]]) for k,x in enumerate(c.launches)));i['catalog'].validate();denied(i);joins.append({'component':'catalog','case':'permuted_launch_ids','permutation':perm,'denied':True})
for swap_lease,swap_family in [(True,False),(False,True),(True,True)]:
 i=inputs();c=i['catalog'];init=next(x for x in c.launches if x.consumer=='db.initdb');server=next(x for x in c.launches if x.consumer=='tls.server')
 def swapped(x):
  other=server if x is init else init if x is server else None
  if other is None:return x
  changes={}
  if swap_lease:changes['lease_resource_id']=other.lease_resource_id
  if swap_family:changes['family_resource_id']=other.family_resource_id
  return replace(x,**changes)
 i['catalog']=replace(c,launches=tuple(swapped(x) for x in c.launches));i['catalog'].validate();denied(i);joins.append({'case':'same_uid1102_swap','lease':swap_lease,'family':swap_family,'standalone_catalog_valid':True,'denied':True})
for remove_uid in (1100,1103,1104,1105,1106):
 i=inputs();c=i['catalog'];i['catalog']=replace(c,resources=tuple(r for r in c.resources if not (r.kind in ('broker','harness') and r.owner_uid==remove_uid)));i['catalog'].validate();denied(i);joins.append({'case':'missing_broker_or_harness','uid':remove_uid,'denied':True})
dump('individually-valid-join-controls.json',joins)
changed=[];baseline=prepare_composition(**inputs()).metadata_sha256
for consumer in [x.consumer for x in inputs()['policies']]:
 i=inputs();i['policies']=tuple(replace(x,public_policy_sha256='f'*64) if x.consumer==consumer else x for x in i['policies'])
 if consumer in ('tls.issuer','db.initdb','tls.server'):
  n=i['native'];i['native']=replace(n,launches=tuple(replace(x,profile=replace(x.profile,native_policy_sha256='f'*64)) if x.consumer==consumer else x for x in n.launches))
 result=prepare_composition(**i);assert result.metadata_sha256!=baseline and json.loads(result.metadata)['qualification_state']=='NOT_GRANTED';changed.append({'kind':'policy','consumer':consumer,'hash_changed':True})
for index,r in enumerate(inputs()['catalog'].resources):
 i=inputs();old_id=r.resource_id;new_id=format(200+index,'032x');n=i['native'];c=i['catalog']
 nr=tuple(replace(x,resource_id=new_id) if x.resource_id==old_id else x for x in n.resources);byid={old.resource_id:new for old,new in zip(n.resources,nr)}
 i['native']=replace(n,resources=nr,launches=tuple(replace(x,lease=byid[x.lease.resource_id],family=byid[x.family.resource_id]) for x in n.launches))
 i['catalog']=replace(c,resources=tuple(replace(x,resource_id=new_id) if x.resource_id==old_id else x for x in c.resources),launches=tuple(replace(x,lease_resource_id=new_id if x.lease_resource_id==old_id else x.lease_resource_id,family_resource_id=new_id if x.family_resource_id==old_id else x.family_resource_id) for x in c.launches))
 result=prepare_composition(**i);assert result.metadata_sha256!=baseline;changed.append({'kind':'resource','old_id':old_id,'new_id':new_id,'hash_changed':True})
for consumer in [x.consumer for x in inputs()['run'].launches]:
 i=inputs();run=i['run'];i['run']=replace(run,launches=tuple(replace(x,public_arguments_sha256='a'*64) if x.consumer==consumer else x for x in run.launches))
 if consumer=='broker':i['broker']=replace(i['broker'],public_arguments_sha256='a'*64)
 elif consumer in ('tls.issuer','db.initdb','tls.server'):
  n=i['native'];i['native']=replace(n,launches=tuple(replace(x,profile=replace(x.profile,public_arguments_sha256='a'*64)) if x.consumer==consumer else x for x in n.launches))
 result=prepare_composition(**i);assert result.metadata_sha256!=baseline;changed.append({'kind':'declared_arguments','consumer':consumer,'hash_changed':True,'actual_arguments_not_observed':True})
dump('coherent-pin-change-controls.json',changed)
class ForeignStr(str):
 calls=0
 def __eq__(self,other):ForeignStr.calls+=1;return True
 def __ne__(self,other):ForeignStr.calls+=1;return False
 __hash__=str.__hash__
class ForeignInt(int):
 calls=0
 def __eq__(self,other):ForeignInt.calls+=1;return True
 def __ne__(self,other):ForeignInt.calls+=1;return False
 __hash__=int.__hash__
types=[]
for component,klass in [('broker',BrokerIdentity),('policies',PolicyPin),('principals',Principal)]:
 for field in klass.__dataclass_fields__:
  i=inputs();original=i[component] if component=='broker' else i[component][0];v=getattr(original,field);bad=replace(original,**{field:ForeignInt(v) if type(v)is int else ForeignStr(v)})
  i[component]=bad if component=='broker' else (bad,)+i[component][1:];ForeignStr.calls=ForeignInt.calls=0;denied(i);assert ForeignStr.calls==ForeignInt.calls==0
  types.append({'component':component,'field':field,'subclass_denied':True,'custom_comparisons':0})
dump('new-field-type-controls.json',types)
def with_root(length):
 i=inputs();n=i['native'];root='/'+'x'*length;resources=tuple(replace(r,path=root+r.path[len(n.approved_root):]) if r.path is not None else r for r in n.resources);byid={r.resource_id:r for r in resources}
 i['native']=replace(n,approved_root=root,resources=resources,launches=tuple(replace(x,lease=byid[x.lease.resource_id],family=byid[x.family.resource_id]) for x in n.launches));i['native'].validate();return i
low,high=1,70000
while low+1<high:
 mid=(low+high)//2
 try:prepare_composition(**with_root(mid));low=mid
 except CompositionFailure:high=mid
near=prepare_composition(**with_root(low));denied(with_root(high));assert len(near.metadata)<=65536 and high==low+1
empty=PreparedComposition(b'{}','0'*64,scope='QUALIFIED')
for value in (near,empty,None):
 try:UnavailableCompositionRuntime().create(value);raise AssertionError('runtime created')
 except FixtureExecutionDisabled:pass
dump('output-boundary-controls.json',{'largest_passing_root_component_chars':low,'passing_encoded_bytes':len(near.metadata),'next_root_length_rejected':high,'native_plan_independently_valid_for_both':True,'three_runtime_denials_including_forged_prepared_value':True})
dump('independent-results.json',{'lossless_planes':2,'inventory_permutations':len(permutations),'individually_valid_join_rejections':len(joins),'coherent_pin_change_fingerprints':len(changed),'exact_new_scalar_type_controls':len(types),'near_boundary_bytes':len(near.metadata),'next_length_denied':True,'scope':'Public metadata preparation only; no controller/journal/registry/runtime instance'})
print(json.dumps({'lossless_planes':2,'permutations':len(permutations),'join_rejections':len(joins),'changed_pin_fingerprints':len(changed),'type_rejections':len(types),'near_boundary_bytes':len(near.metadata)}))
