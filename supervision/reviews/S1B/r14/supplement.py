from pathlib import Path
import hashlib,json,re,copy,sys
R=Path(__file__).resolve().parent;P=R.parents[3];S=P/'supervision/requests/S1A/S1A-REQ-014';C=R/'candidate'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,o):(R/n).write_text(json.dumps(o,indent=2)+'\n',encoding='utf-8')
maps=json.loads((C/'SECTION-MAP-REVIEW.json').read_text())['mappings'];assert len(maps)==24
mapresults=[]
for m in maps:
 p=C/m['path'];t=p.read_text(encoding='utf-8');docid=re.search(r'^doc_id:\s*(.+)$',t,re.M)[1]
 assert docid==m['doc_id'] and sha(p)==m['sha256'] and t.splitlines()[m['line']-1]==m['actual_heading']
 mapresults.append({'doc_id':docid,'heading':m['actual_heading'],'line':m['line'],'sha256':sha(p)})
dump('mapping-audit.json',mapresults)
rows=[]
for base in ['delivery/engineering/E00','claude-codex-stage-kit-1.0.1']:
 for p in sorted((S/base).rglob('*.md')):
  rel=p.relative_to(S);t=p.read_text(encoding='utf-8')
  assert '## E0-CHG-A13' in t and 'S1B-E004-012-F01/F02/F03' in t
  found=None
  for n in range(13,0,-1):
   q=P/f'supervision/requests/S1A/S1A-REQ-{n:03d}'/rel
   if q.is_file():found=q;break
  prefix=None if found is None else p.read_bytes().startswith(found.read_bytes())
  if found is not None:assert prefix,str(rel)
  rows.append({'path':rel.as_posix(),'sha256':sha(p),'most_recent_prior_immutable_path':None if found is None else found.relative_to(P).as_posix(),'prior_sha256':None if found is None else sha(found),'prior_is_exact_prefix':prefix,'A13_present':True})
assert len(rows)==15
dump('continuity-audit.json',rows)
old=json.loads((P/'evidence/documentation-1.0.1/before-sha256.json').read_text(encoding='utf-8'))['roots'];count=0
for base,files in old.items():
 for n,h in files.items():assert sha(P/base/n)==h;count+=1
assert count==3463
held={'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b','LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d','LalaPay-2.1.0-Updated-Documentation.zip':'5b7430e6c7599673643349d0431d8e63a09deaf36301935d10d16afe0fedf552','LalaPay-3.0.0-Candidate-Documentation.zip':'d3d08de09f96996dbd72a709dff4afd078774e2e4dbb354b72e85d13b21f568d'}
for n,h in held.items():assert sha(P/'outputs'/n)==h
dump('held-preservation.json',{'held_originals':count,'archives':held,'scope':'Read-only current identities for explicitly frozen preservation invariants; candidate inputs never replaced with live bytes'})
# Independent metadata probes, not operating-system authentication or cryptography.
sys.path.insert(0,str(C/'scripts'));import verify_candidate_contract as v
c=json.loads((C/'FIXTURE-CONTRACT.json').read_text())
registered=[2105,1105,1105]
packet={'connected_peer':registered,'sender_credentials':registered,'credential_records':1,'sender_alive':True,'same_start_time':True,'same_executable':True,'length':4096,'flags':[],'ancillary':['SCM_CREDENTIALS'],'privileged_sender':False,'fd_export_allowed':False,'unauthorized_response_reader':False}
assert v.model_message_sender(packet,registered)
wrong=copy.deepcopy(packet);wrong['sender_credentials']=[2900,1106,1106];assert not v.model_message_sender(wrong,registered)
stale=copy.deepcopy(packet);stale['connected_peer']=[2900,1106,1106];assert v.model_message_sender(stale,registered)
for phase in ['ROOT_READY','CERTIFICATE_ISSUE','INITDB','PROVISION','TEST','TEARDOWN']:
 for plane in ['local','ci']:
  assert not v.model_binding(c,f'secret://{plane}/fixture-store-root/'+('a'*32)+'/encryption-key',plane,'a'*32,'store.crypto',1100,phase)
counter=0;seen=[]
for _ in range(32):counter=v.model_reserve_nonce(counter);seen.append(counter)
assert seen==list(range(1,33))
try:v.model_reserve_nonce(counter)
except ValueError:pass
else:raise AssertionError('Nonce exhaustion not rejected')
sec=(C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
assert 'exactly one request and response, then closes' in sec and 'only the one launcher-registered broker FD' in sec and 'allow new AF_UNIX sockets/socketpairs after admission' in sec
available=c['request_protocol']['requests_per_connection']*1
required_provision=sum(1 for t in c['binding_tuples'] if t['consumer']=='db.provision' and t['phase']=='PROVISION')
assert available==1 and required_provision==4
dump('independent-model-review.json',{'original_sender_fault_model':'wrong actual sender rejected while original connector remains registered/live; actual sender remains controlling','root_external_reads':'12 broker-consumer local/ci+phase combinations denied','nonce_reservation':'1..32 unique;33rd rejected, no crypto','S1B-SRC-014-F01':{'model_kind':'Capacity inference from owner/projection; not executable socket test','admitted_broker_fds':1,'requests_per_connection':c['request_protocol']['requests_per_connection'],'available_exchanges_without_forbidden_new_fd':available,'required_distinct_PROVISION_references':required_provision,'ordinary_connection_plus_one_reconnect_requests':2,'supported_by_owner_lines':[77,78,91,97,105],'result':'Contract lacks a permitted repeated exchange path'},'scope':'Static metadata models; no keys, credentials, TLS, encryption/decryption or Linux syscall experiment'})
print('24 exact doc_id/heading mappings;15 continuity records;3463 originals;4 held ZIPs; metadata probes verified')
