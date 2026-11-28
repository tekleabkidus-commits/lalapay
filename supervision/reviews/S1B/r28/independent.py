from pathlib import Path
import sys,json
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'))
from author_fixture_helpers import *
from protocol import PHASES
from audit_catalog import OUTCOMES
def dump(n,v):(R/n).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
# Independent transcription of source security09 section8 and section9.3.
socket_grants={('database-app-rw','password','db.runtime','TEST'),('database-app-migrate','password','db.migrate','PROVISION'),('database-app-migrate','password','db.migrate','TEST'),('database-app-ro','password','db.readonly','TEST'),('database-bootstrap','password','db.provision','PROVISION'),('database-bootstrap','password','db.provision','TEARDOWN'),('database-role-verifier','app_rw','db.provision','PROVISION'),('database-role-verifier','app_migrate','db.provision','PROVISION'),('database-role-verifier','app_ro','db.provision','PROVISION')}
native={'tls.issuer':(1101,'CERTIFICATE_ISSUE','database-tls-issuer','private-key'),'db.initdb':(1102,'INITDB','database-bootstrap','password'),'tls.server':(1102,'TLS_START','database-tls-server','private-key')}
native_grants={(ns,item,consumer,phase) for consumer,(uid,phase,ns,item) in native.items()}
uid_map={'db.provision':1103,'db.migrate':1104,'db.runtime':1105,'db.readonly':1106,'tls.issuer':1101,'db.initdb':1102,'tls.server':1102,'store.crypto':1100,'broker':1100}
phases=tuple(PHASES)+('CLEANUP_PENDING',)
def accepted(e,c):
 try:raw=encode_event(e,context=c);assert json.loads(raw)['event']==e;return True
 except CatalogFailure as exc:assert str(exc)=='AUDIT_CATALOG_INVALID';return False
grants=[]
for plane in ('local','ci'):
 c=context(plane)
 for op in ('read','decrypt_object'):
  for (ns,item),cls in CLASSES.items():
   for consumer,uid in uid_map.items():
    for phase in phases:
     e=event(op,c);e.update(reference=c.reference(ns,item),**{'class':cls},phase=phase)
     if op=='read':e.update(consumer=consumer,uid=uid)
     else:e['recipient']=consumer
     expected=(ns,item,consumer,phase) in (socket_grants if op=='read' else socket_grants|native_grants)
     actual=accepted(e,c);assert actual==expected,(plane,op,ns,item,consumer,phase)
     grants.append({'plane':plane,'operation':op,'namespace':ns,'item':item,'consumer':consumer,'phase':phase,'allowed':actual})
assert len(grants)==3888 and sum(x['allowed'] for x in grants)==42;dump('grant-matrix.json',grants)
generation=[];root=[];native_rows=[];outcomes=[]
for plane in ('local','ci'):
 c=context(plane)
 for op in ('store.generate.db','store.derive.scram','store.generate.tls','encrypt_object'):
  for (ns,item),cls in CLASSES.items():
   correct_op='store.generate.tls' if ns.startswith('database-tls-') else 'store.derive.scram' if ns=='database-role-verifier' else 'store.generate.db'
   correct_phase='CERTIFICATE_ISSUE' if ns.startswith('database-tls-') else 'INITDB'
   for phase in phases:
    e=event(op,c);e.update(reference=c.reference(ns,item),**{'class':cls},phase=phase);want=phase==correct_phase and op in (correct_op,'encrypt_object');actual=accepted(e,c);assert actual==want
    generation.append({'plane':plane,'operation':op,'namespace':ns,'item':item,'phase':phase,'allowed':actual})
 for op in ('generate_root','destroy_root'):
  for consumer in ('store.crypto','db.provision','tls.issuer'):
   for phase in phases:
    e=event(op,c);e.update(consumer=consumer,uid=uid_map[consumer],phase=phase);want=consumer=='store.crypto' and phase in ({'ROOT_READY'} if op=='generate_root' else {'TEARDOWN','CLEANUP_PENDING'});actual=accepted(e,c);assert actual==want
    root.append({'plane':plane,'operation':op,'consumer':consumer,'phase':phase,'allowed':actual})
 for launch in c.launches:
  uid,original,ns,item=native[launch.consumer]
  for op in ('lease.publish','native.launch','native.identity','native.retire'):
   for rid in (launch.lease_resource_id,launch.family_resource_id):
    for phase in phases:
     e=event(op,c);e.update(consumer=launch.consumer,uid=uid,phase=phase,launch_id=launch.launch_id,resource_id=rid,reference=c.reference(ns,item),**{'class':CLASSES[ns,item]})
     want=rid==(launch.lease_resource_id if op=='lease.publish' else launch.family_resource_id) and phase in ({original,'TEARDOWN','CLEANUP_PENDING'} if op=='native.retire' else {original});actual=accepted(e,c);assert actual==want
     native_rows.append({'plane':plane,'operation':op,'consumer':launch.consumer,'phase':phase,'resource_id':rid,'allowed':actual})
 for op in SCHEMAS:
  for outcome in sorted(OUTCOMES):
   e=event(op,c);e['outcome']=outcome;want=(outcome=='INERT_DENIED')==(op=='request.denied');actual=accepted(e,c);assert actual==want;outcomes.append({'plane':plane,'operation':op,'outcome':outcome,'allowed':actual})
assert len(generation)==864 and sum(r['allowed'] for r in generation)==36
assert len(root)==144 and sum(r['allowed'] for r in root)==6
assert len(native_rows)==576 and sum(r['allowed'] for r in native_rows)==36
assert len(outcomes)==180 and sum(r['allowed'] for r in outcomes)==138
for name,rows in [('generation-matrix.json',generation),('root-matrix.json',root),('native-matrix.json',native_rows),('outcome-matrix.json',outcomes)]:dump(name,rows)
class CustomStr(str):
 calls=0
 def __eq__(self,other):CustomStr.calls+=1;return True
 def __ne__(self,other):CustomStr.calls+=1;return False
 __hash__=str.__hash__
class CustomInt(int):
 calls=0
 def __eq__(self,other):CustomInt.calls+=1;return True
 def __ne__(self,other):CustomInt.calls+=1;return False
 __hash__=int.__hash__
typed=[];c=context()
for op in SCHEMAS:
 e=event(op,c)
 for key,value in e.items():
  if value is None:continue
  bad=dict(e);bad[key]=CustomInt(value) if type(value)is int else CustomStr(value);CustomStr.calls=CustomInt.calls=0
  assert not accepted(bad,c) and CustomStr.calls==CustomInt.calls==0;typed.append({'operation':op,'field':key,'subclass_denied_without_comparison':True})
dump('event-scalar-controls.json',typed)
contexts=[]
for carrier,fields in [('resource',tuple(CatalogResource.__dataclass_fields__)),('launch',tuple(CatalogLaunch.__dataclass_fields__)),('context',('plane','run_id','contract_sha256','expires_at_unix_ms','launcher_pid','launcher_start_ticks'))]:
 for field in fields:
  original=c.resources[0] if carrier=='resource' else c.launches[0] if carrier=='launch' else c;v=getattr(original,field);v=CustomInt(v) if type(v)is int else CustomStr(v)
  changed=replace(original,**{field:v});bad=replace(c,resources=(changed,)+c.resources[1:]) if carrier=='resource' else replace(c,launches=(changed,)+c.launches[1:]) if carrier=='launch' else changed
  CustomStr.calls=CustomInt.calls=0;assert not accepted(event('read',c),bad) and CustomStr.calls==CustomInt.calls==0;contexts.append({'carrier':carrier,'field':field,'denied_without_custom_comparison':True})
minimum=replace(c,resources=c.resources[:6]);assert accepted(event('read',minimum),minimum)
extras=tuple(CatalogResource(format(i+100,'032x'),'namespace',1100) for i in range(58));maximum=replace(c,resources=c.resources[:6]+extras);assert accepted(event('read',maximum),maximum)
assert not accepted(event('read',c),replace(maximum,resources=maximum.resources+(CatalogResource('f'*32,'namespace',1100),)))
dump('context-controls.json',{'nested_type_cases':contexts,'minimum6_accepted':True,'maximum64_accepted':True,'65_resources_denied':True})
e=event('read',c);raw=json.dumps(e).encode();encoded=encode_event(e,context=c)
valid=raw+b' '*(4096-len(raw));assert len(valid)==4096 and parse_event(valid,context=c)==encoded
bad_inputs=[valid+b' ',b'\xef\xbb\xbf'+raw,b'\xff',b'{}',b'null',b'[]',raw+raw,raw+b'\0',b'{"operation":"read","operatio\\u006e":"read"}',b'{"operation":NaN}',b'{"operation":Infinity}',b'['*1500+b']'*1500]
for bad in bad_inputs:
 try:parse_event(bad,context=c);raise AssertionError('bad framing accepted')
 except CatalogFailure as exc:assert str(exc)=='AUDIT_CATALOG_INVALID'
for op in SCHEMAS:
 a=event(op,c);b=dict(reversed(list(a.items())));assert encode_event(a,context=c)==encode_event(b,context=c)==parse_event(json.dumps(a).encode(),context=c)
 try:UnavailableCatalogEmitter().emit(encode_event(a,context=c));raise AssertionError('emitter allowed')
 except FixtureExecutionDisabled:pass
dump('framing-controls.json',{'4096_byte_event_accepted':True,'malformed_inputs_denied':len(bad_inputs),'18_schema_canonical_roundtrips':True,'18_emitter_denials':True})
dump('independent-results.json',{'grant_cases':len(grants),'grant_allows':42,'generation_cases':len(generation),'generation_allows':36,'root_cases':len(root),'root_allows':6,'native_cases':len(native_rows),'native_allows':36,'outcome_cases':len(outcomes),'outcome_allows':138,'scalar_cases':len(typed),'context_scalar_cases':len(contexts),'malformed_frames':len(bad_inputs),'scope':'Stateless inert payload catalog only; no operation authorization or durable emission'})
print(json.dumps({'grant_cases':len(grants),'generation_cases':len(generation),'root_cases':len(root),'native_cases':len(native_rows),'outcome_cases':len(outcomes),'scalar_cases':len(typed),'context_cases':len(contexts),'malformed_frames':len(bad_inputs)}))
