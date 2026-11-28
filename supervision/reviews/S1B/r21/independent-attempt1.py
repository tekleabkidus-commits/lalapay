from pathlib import Path
import sys,json,base64,struct,dataclasses,copy,pickle,threading
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'candidate-fixture'));import object_format as o
from precheck import FixtureExecutionDisabled
RUN='c'*32;HASH='12'*32;INERT=b'B-INERT-CIPHERTEXT-LABEL';TAG=b'B-NOT-A-GCM-TAG!!';assert len(TAG)==16
def binding(plane='ci',ns='database-app-rw',item='password',expiry=123456789):return o.ExpectedBinding(plane,ns,item,RUN,o.CLASSES[ns,item],expiry,HASH)
def raw(e,**changes):
 d={'format':'LPFXENC1','reference':e.reference,'class':e.class_id,'run_id':e.run_id,'object_version':1,'expires_at_unix_ms':e.expires_at_unix_ms,'contract_sha256':e.contract_sha256,'nonce_b64':base64.b64encode((1).to_bytes(12,'big')).decode(),'ciphertext_b64':base64.b64encode(INERT).decode(),'tag_b64':base64.b64encode(TAG).decode()};d.update(changes);return json.dumps(d,separators=(',',':')).encode()
def parse(data,e=None,now=0):return o.parse_record(data,expected=e or binding(),reservation=o.NonceReservation(1),now_unix_ms=now)
contract=json.loads((R/'candidate-documentation-3.0.0-r3/FIXTURE-CONTRACT.json').read_text());identities={(t['namespace'],t['item']) for t in contract['binding_tuples']};assert identities==set(o.CLASSES) and len(identities)==9
aad_cases=[]
for plane in ['local','ci']:
 for ns,item in sorted(identities):
  e=binding(plane,ns,item,2**64-1);ref=f'secret://{plane}/{ns}/{RUN}/{item}'.encode();cl=e.class_id.encode()
  expected=b'LPFXENC1'+struct.pack('>I',len(ref))+ref+struct.pack('>I',len(cl))+cl+RUN.encode()+struct.pack('>QQ',1,2**64-1)+bytes.fromhex(HASH)
  assert o.associated_data(e)==expected and parse(raw(e),e,2**64-2).aad==expected
  aad_cases.append({'plane':plane,'namespace':ns,'item':item,'aad_length':len(expected),'max_uint64_expiry_supported':True})
e=binding();negative=0
def deny(data,expected=None,now=0):
 global negative
 try:parse(data,expected,now)
 except o.ObjectFormatFailure:negative+=1
 else:raise AssertionError('Malformed/binding fault accepted')
for field in o.FORMAT_FIELDS:
 for value in [None,True,False,0,1.0,[],{}]:deny(raw(e,**{field:value}))
for field in o.FORMAT_FIELDS:
 d=json.loads(raw(e));d.pop(field);deny(json.dumps(d).encode())
base=raw(e)
for data in [base[:-1]+b',"\\u0066ormat":"LPFXENC1"}',base+b'{}',b'\xef\xbb\xbf'+base,b'\xff',b'null',b'[]',b'['*2000+b']'*2000,base+b' '*(16385-len(base))]:deny(data)
parse(base+b' '*(16384-len(base)))
for field in ['nonce_b64','ciphertext_b64','tag_b64']:
 for value in ['AB==','QQ===','QQ==\n','é','']:
  deny(raw(e,**{field:value}))
for size in [0,8193]:deny(raw(e,ciphertext_b64=base64.b64encode(b'x'*size).decode()))
assert len(parse(raw(e,ciphertext_b64=base64.b64encode(b'x'*8192).decode())).ciphertext)==8192
for now in [e.expires_at_unix_ms,e.expires_at_unix_ms+1,-1,10**400,True,0.0,None]:deny(base,now=now)
for change in [dict(plane='local'),dict(run_id='d'*32),dict(contract_sha256='34'*32),dict(expires_at_unix_ms=e.expires_at_unix_ms+1),dict(namespace='database-app-ro')]:deny(base,dataclasses.replace(e,**change))
for changed in [dict(plane='production'),dict(namespace='fixture-store-root',item='encryption-key',class_id='fixture-store-root-encryption-key'),dict(expires_at_unix_ms=2**64),dict(expires_at_unix_ms=0),dict(object_version=True),dict(contract_sha256='F'*64)]:
 try:o.associated_data(dataclasses.replace(e,**changed))
 except o.ObjectFormatFailure:negative+=1
 else:raise AssertionError('Invalid expected metadata accepted')
unverified=parse(raw(e,tag_b64=base64.b64encode(b'x'*16).decode()));assert type(unverified) is o.UnverifiedRecord and unverified.tag==b'x'*16 and 'not authenticated' in repr(unverified) and INERT.decode() not in repr(unverified)
for name in ['plaintext','authenticated','verified','is_authenticated']:assert not hasattr(unverified,name)
for operation in ['generate_root','encrypt_object','decrypt_object','destroy_root']:
 try:getattr(o.UnavailableRootCrypto(),operation)(unverified,approved=True)
 except FixtureExecutionDisabled:pass
 else:raise AssertionError('Crypto enabled')
allocator=o.NonceReservations();barrier=threading.Barrier(8)
def worker(_):
 barrier.wait(timeout=10);success=[];denied=0
 for _ in range(16):
  try:success.append(allocator.reserve())
  except o.ObjectFormatFailure:denied+=1
 return success,denied
with ThreadPoolExecutor(max_workers=8) as pool:results=list(pool.map(worker,range(8)))
reservations=[v for batch,_ in results for v in batch];denied=sum(n for _,n in results);assert sorted(v.counter for v in reservations)==list(range(1,33)) and len({v.bytes() for v in reservations})==32 and denied==96
for _ in range(3):
 try:allocator.reserve()
 except o.ObjectFormatFailure:pass
 else:raise AssertionError('Exhaustion reset')
disabled=o.NonceReservations();assert disabled.reserve().counter==1;disabled.disable()
for _ in range(3):
 try:disabled.reserve()
 except o.ObjectFormatFailure:pass
 else:raise AssertionError('Disable reset')
for obj in [allocator,disabled,unverified]:
 for serializer in [copy.copy,copy.deepcopy,pickle.dumps]:
  try:serializer(obj)
  except TypeError:pass
  else:raise AssertionError('Copy/serialization allowed')
(R/'independent-results.json').write_text(json.dumps({'scope':'Inert structural record/AAD and single-process allocator thread checks; no key, AES/GCM, authenticated value, or material generated','aad_cases':aad_cases,'negative_structural_binding_cases':negative,'exact_16384_record_8192_ciphertext_boundaries':'PASS','valid_length_tag_tamper':'Still UnverifiedRecord; all four crypto methods raise FixtureExecutionDisabled','threaded_allocator':{'threads':8,'attempts':128,'unique_successes':32,'exhaustion_denials':96,'counters':'1..32','post_exhaustion_denials':3},'disable_and_copy_controls':'Explicit disable remains terminal; copy/deepcopy/pickle rejected for allocator and record','known_unimplemented_boundaries':['sealed expected authority','run/root association and reserved-object identity','phase/object deletion/replay authorization','actual cryptography and nonce use','durable audit','cross-process/fork/recovery']},indent=2)+'\n',encoding='utf-8')
print(f'18 independent exact AAD records, {negative} structural/binding negatives, bounds/redaction/unavailable crypto and8-thread128-attempt allocator controls pass')
