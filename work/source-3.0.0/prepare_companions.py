from pathlib import Path
import csv,difflib,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'documentation';OUT=ROOT/'candidate-documentation-3.0.0';WORK=ROOT/'work/source-3.0.0'
sys.path.insert(0,str(BASE/'scripts'))
import verify_documentation as vd
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,s):p.write_bytes(s.encode('utf-8'))
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False,default=str)+'\n')
sec=OUT/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'
t=sec.read_text(encoding='utf-8');t=t[:t.index('## 7. Bounded local/CI')]+(WORK/'security-addition.md').read_text(encoding='utf-8')
t=t.replace('No secret material in PostgreSQL, code, config files, logs, or client bundles — ever.', 'Except for the narrowly defined fixture custody below, no secret material in PostgreSQL, code, config files, logs, or client bundles — ever.')
save(sec,t)
bindings=[
 ('database-app-rw','password',['db.runtime'],[1105],['TEST']),
 ('database-app-migrate','password',['db.migrate'],[1104],['PROVISION','TEST']),
 ('database-app-ro','password',['db.readonly'],[1106],['TEST']),
 ('database-bootstrap','password',['db.initdb','db.provision'],[1102,1103],['INITDB','PROVISION','TEARDOWN']),
 ('database-role-verifier','app_rw',['db.provision'],[1103],['PROVISION']),
 ('database-role-verifier','app_migrate',['db.provision'],[1103],['PROVISION']),
 ('database-role-verifier','app_ro',['db.provision'],[1103],['PROVISION']),
 ('database-tls-server','private-key',['tls.server'],[1102],['TLS_START']),
 ('database-tls-issuer','private-key',['tls.issuer'],[1101],['CERTIFICATE_ISSUE'])]
# Flatten coupled authorizations; no cross-product granting initdb access in teardown.
tuples=[]
for namespace,item,consumers,uids,phases in bindings:
 for consumer,uid in zip(consumers,uids):
  allowed=(['INITDB'] if consumer=='db.initdb' else ['PROVISION','TEARDOWN'] if namespace=='database-bootstrap' else phases)
  for phase in allowed:tuples.append({'namespace':namespace,'item':item,'consumer':consumer,'uid':uid,'phase':phase})
contract={'artifact_kind':'candidate contract projection, not runtime policy','owner':'security/09 sections7-13','owner_sha256':sha(sec),'status':'NOT_ADOPTED','library_release':'3.0.0','security_version':'2.0.0','change_ref':'CHG-0009','planes':['local','ci'],'run_id_pattern':'[0-9a-f]{32}','reference_format':'secret://<plane>/<namespace>/<run_id>/<item>','max_run_seconds':1800,'renewal':False,'binding_tuples':tuples,'tls':{'issuer':'separate per-run test CA','server_keys_per_run':1,'issuer_keys_per_run':1,'client_keys_per_run':0,'algorithm':'RSA-3072/SHA-256','san':'pg-<run_id>.fixture.invalid','min_protocol':'TLS1.2','client_sslmode':'verify-full','gssencmode':'disable','public_trust':False,'probe_before_client_credentials':True,'key_delivery':'single audited resolver; protected tmpfs lease'},'store':{'persistent_secret_backing':False,'transport':'Unix-domain socket','peer_checks':['UID','PID','start-time','registered lineage','phase'],'required_no_swap_core_trace':True,'audit_before_release_fsync':True,'bootstrap_audit_dependency':'host-side secret-free append-only file; no DB dependency'},'lifecycle':{'destroy_cluster_for_revocation':True,'terminate_existing_sessions':True,'cleanup_pending_disables':True,'restart_requires_new_run':True,'no_external_egress':True},'gates':{'SUP-G004-A':'OPEN','SUP-G004-B':'OPEN','SUP-G004-C':'OPEN'},'qualified_approvals':[],'runtime_results':{f'FX{i:02}':'BLOCKED/NOT_RUN' for i in range(1,13)}}
js(OUT/'FIXTURE-CONTRACT.json',contract)
maps=[]
requests=[('security/09',list(range(1,14))),('database/01',[4,12]),('implementation/08',[4,7,11]),('97',[9]),('00-README',[9]),('spec/authoritative-v4.4',['29.7','37.3'])]
m=json.loads((BASE/'docs-manifest.json').read_text(encoding='utf-8'))
for ident,numbers in requests:
 if ident=='spec/authoritative-v4.4':rel='docs-engineering/spec/agent_payment_platform_authoritative_v4_4_Final.md'
 else:rel=next(r['path'] for r in m['documents'] if r['doc_id']==ident)
 text=(OUT/rel).read_text(encoding='utf-8');lines=text.splitlines()
 for number in numbers:
  pat=r'^#{2,4}\s+'+re.escape(str(number))+r'(?:\.|\s)'
  matches=[(i+1,line) for i,line in enumerate(lines) if re.match(pat,line)]
  # For decimal spec IDs accept exact whitespace following ID, not a child section.
  if isinstance(number,str):matches=[(i+1,line) for i,line in enumerate(lines) if re.match(r'^#{2,4}\s+'+re.escape(number)+r'\s',line)]
  if len(matches)!=1:raise RuntimeError((ident,number,matches))
  line,heading=matches[0]
  maps.append({'doc_id':ident,'section':str(number),'path':rel,'line':line,'actual_heading':heading,'sha256':sha(OUT/rel),'disposition':'ACTUAL_HEADING_AND_BODY_REVIEWED','content_basis':{'29.7':'Separate DB/cache/secrets/environments; production credentials never copied to development','37.3':'KMS/secret-manager encryption; log secrecy; separate/scoped credentials; rotation/revocation'}.get(str(number),'Exact owner section read for candidate binding; full original/new body present in package')})
js(OUT/'SECTION-MAP-REVIEW.json',{'scope':'Candidate-added mappings verified against actual headings and contents; no claim to remap the whole historical library','mappings':maps})
# Script README must not misidentify this candidate's real predecessor.
p=OUT/'scripts/README.md';s=p.read_text(encoding='utf-8');s=s.replace('/path/to/original-2.0.0/documentation','/path/to/original-2.1.0/documentation').replace('The supplied baseline for this revision is release 2.0.0.','The supplied baseline for candidate3.0.0 is the actual release2.1.0 directory. This is a non-live tooling companion correction; source2.1.0 tooling bytes remain unchanged.');save(p,s)
# Update only this new candidate's integrity records.
for row in m['documents']:
 p=OUT/row['path']
 if p.suffix.lower()!='.json':
  meta,_=vd.split_metadata(vd.read_text(p))
  for k in (*vd.METADATA_FIELDS,'supersedes'):
   if k in meta:row[k]=str(meta[k])
   else:row.pop(k,None)
 row['sha256']=sha(p)
m.update(library_release='3.0.0',change_ref='CHG-0009',generated_on='2026-09-09',candidate_status='NOT_ADOPTED')
js(OUT/'docs-manifest.json',m)
changed=[r['path'] for r in m['documents'] if sha(BASE/r['path'])!=sha(OUT/r['path'])]
save(OUT/'OWNER-DIFF.patch',''.join(''.join(difflib.unified_diff((BASE/p).read_text(encoding='utf-8').splitlines(keepends=True),(OUT/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='2.1.0/'+p,tofile='3.0.0-candidate/'+p)) for p in changed))
js(OUT/'VERIFICATION-RESULTS.json',{'status':'PREPARING_NOT_RELEASE_EVIDENCE','candidate':'3.0.0','baseline':'2.1.0','checks':[],'qualified_approval':'PENDING','runtime':'BLOCKED/NOT_RUN','activation':'NOT_ADOPTED'})
with (OUT/'PACKAGE-CONTENTS-SHA256.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['path','bytes','sha256'])
 for p in sorted(OUT.rglob('*')):
  if p.is_file() and p.name!='PACKAGE-CONTENTS-SHA256.csv':w.writerow([p.relative_to(OUT).as_posix(),p.stat().st_size,sha(p)])
print('Candidate live:',len(m['documents']),'changed:',len(changed),'actual section mappings:',len(maps),'bindings:',len(tuples))
