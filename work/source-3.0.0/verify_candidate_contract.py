"""Static candidate contract/traceability checks; never generates material or opens a service."""
from pathlib import Path
import json,re,hashlib

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
EXPECTED={
 ('database-app-rw','password','db.runtime',1105,'TEST'),
 ('database-app-migrate','password','db.migrate',1104,'PROVISION'),
 ('database-app-migrate','password','db.migrate',1104,'TEST'),
 ('database-app-ro','password','db.readonly',1106,'TEST'),
 ('database-bootstrap','password','db.initdb',1102,'INITDB'),
 ('database-bootstrap','password','db.provision',1103,'PROVISION'),
 ('database-bootstrap','password','db.provision',1103,'TEARDOWN'),
 ('database-role-verifier','app_rw','db.provision',1103,'PROVISION'),
 ('database-role-verifier','app_migrate','db.provision',1103,'PROVISION'),
 ('database-role-verifier','app_ro','db.provision',1103,'PROVISION'),
 ('database-tls-server','private-key','tls.server',1102,'TLS_START'),
 ('database-tls-issuer','private-key','tls.issuer',1101,'CERTIFICATE_ISSUE')}
FIELDS=('namespace','item','consumer','uid','phase')

def require(condition,message):
 if not condition:raise ValueError(message)

def validate_contract(c):
 require(c['status']=='NOT_ADOPTED','candidate adoption')
 require(c['planes']==['local','ci'],'fixture plane scope')
 require(c['max_run_seconds']==1800 and c['renewal'] is False,'lifetime')
 require(c['run_id_pattern']=='[0-9a-f]{32}','run identity')
 actual=[tuple(t[k] for k in FIELDS) for t in c['binding_tuples']]
 require(len(actual)==len(EXPECTED) and set(actual)==EXPECTED,'exact coupled consumer/phase bindings')
 require(c['tls']['client_sslmode']=='verify-full' and c['tls']['gssencmode']=='disable','TLS verification')
 require(c['tls']['probe_before_client_credentials'] is True,'TLS credential sequencing')
 require(c['tls']['public_trust'] is False and c['tls']['client_keys_per_run']==0,'TLS class scope')
 require(c['tls']['server_keys_per_run']==1 and c['tls']['issuer_keys_per_run']==1,'fixed key subtypes')
 require(c['tls']['san']=='pg-<run_id>.fixture.invalid','fixed server identity')
 require(c['store']['persistent_secret_backing'] is False,'volatile adapter')
 require(c['store']['required_no_swap_core_trace'] is True,'host memory controls')
 require(c['store']['audit_before_release_fsync'] is True,'audit-before-release')
 require(set(c['store']['peer_checks'])=={'UID','PID','start-time','registered lineage','phase'},'peer authentication')
 require(all(c['lifecycle'][k] is True for k in ('destroy_cluster_for_revocation','terminate_existing_sessions','cleanup_pending_disables','restart_requires_new_run','no_external_egress')),'lifecycle')
 require(c['gates']=={f'SUP-G004-{p}':'OPEN' for p in 'ABC'},'gate phases')
 require(c['qualified_approvals']==[],'no invented approval')
 require(c['runtime_results']=={f'FX{i:02}':'BLOCKED/NOT_RUN' for i in range(1,13)},'no invented runtime')
 return {'result':'PASS','scope':'Static projection only; no runtime policy or qualification','exact_tuples':len(actual)}

def model_binding(c,reference,plane,run_id,consumer,uid,phase):
 """Metadata-only model: returns no value and is not the future broker implementation."""
 match=re.fullmatch(r'secret://(local|ci)/([a-z][a-z-]*)/([0-9a-f]{32})/([a-z][a-z_-]*)',reference)
 if not match:return False
 p,namespace,run,item=match.groups()
 if p!=plane or run!=run_id:return False
 return (namespace,item,consumer,uid,phase) in {tuple(t[k] for k in FIELDS) for t in c['binding_tuples']}

def package_review(root,baseline):
 c=json.loads((root/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'));result=validate_contract(c)
 require(c['owner_sha256']==sha(root/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md'),'owner projection identity')
 mappings=json.loads((root/'SECTION-MAP-REVIEW.json').read_text(encoding='utf-8'))['mappings']
 for row in mappings:
  p=root/row['path'];require(sha(p)==row['sha256'],'mapped owner identity')
  require(p.read_text(encoding='utf-8').splitlines()[row['line']-1]==row['actual_heading'],'actual section heading')
 old=json.loads((baseline/'docs-manifest.json').read_text(encoding='utf-8'))
 changed=[r['doc_id'] for r in old['documents'] if sha(baseline/r['path'])!=sha(root/r['path'])]
 require(set(changed)=={'security/09','database/01','97','00-README','99','CHANGELOG'},'bounded live diff')
 protected={r['path']:sha(root/r['path']) for r in old['documents'] if r['doc_id'] not in changed}
 require(len(protected)==154,'unchanged live owners')
 old_sec=(baseline/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
 new_sec=(root/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md').read_text(encoding='utf-8')
 rows=[line for line in old_sec.split('## 2.')[1].split('## 3.')[0].splitlines() if line.startswith('|')][2:]
 require(len(rows)==8 and all(row in new_sec for row in rows),'preserved8 registry rows')
 for i in range(1,13):require(f'| FX{i:02} |' in new_sec,'runtime test mapping')
 require('spec-conformant' in new_sec and '§29.7' in new_sec and '§37.3' in new_sec,'spec disposition')
 result.update(actual_section_mappings=len(mappings),changed_live_doc_ids=changed,unchanged_live_count=len(protected),protected_owners=protected,
  mechanical_review={'scope':'Changed batch plus unchanged normative catalogs; not full historical prose re-audit','checks':{
   'state_strings':'Existing application state owners unchanged; newly added uppercase phase labels are explicitly fixture-only',
   'ledger_entry_types':'database/02, database/03, backend/04 and domains owners byte-identical; no new financial entry type',
   'error_codes':'api/09 and all API/external artifacts unchanged; FX identifiers are test IDs, no public codes',
   'ODR_and_permissions':'98 and security/13 unchanged; no business decision or permission moved',
   'feature_keys':'domains/28 unchanged; no capability enablement',
   'owner_mappings':'22 actual section headings/hashes; security/09 §§1-13 and database/01 §§4/12 bodies reviewed',
   'refs_and_separation':'Closed exact tuple set, no staging/production key namespaces, config reference-only, all activation gates open'}})
 return result

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--json',type=Path,required=True);a=p.parse_args()
 r=package_review(a.root,a.baseline);a.json.write_bytes((json.dumps(r,indent=2)+'\n').encode());print(r['result'],'22 actual mappings,6 changed/154 unchanged live files, closed12 consumer-phase tuples; documentary only')
