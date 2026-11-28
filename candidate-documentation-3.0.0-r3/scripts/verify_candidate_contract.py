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
 require(set(c['store']['peer_checks'])=={'per-message SCM_CREDENTIALS PID/UID/GID','launch-held pidfd','start-time','registered lineage','phase','no privileged credentials'},'per-request sender authentication')
 p=c['request_protocol']
 require(p['socket']=='SOCK_SEQPACKET' and p['receive']=='recvmsg' and p['SO_PASSCRED'] is True,'message credential transport')
 require(p['max_packet_bytes']==4096 and p['requests_per_connection']==64 and p['credential_records']==1,'complete bounded framing')
 require(set(p['reject_flags'])=={'MSG_TRUNC','MSG_CTRUNC'},'truncated packet rejection')
 require(set(p['reject_ancillary'])=={'SCM_RIGHTS','missing credentials','duplicate credentials','unknown ancillary'},'ancillary rejection')
 require(p['sender_basis']=='kernel per-message SCM_CREDENTIALS; never connection-only SO_PEERCRED','sender not connection')
 require(all(p[k] is True for k in ('match_launch_pidfd_ids','drop_client_capabilities','reject_descriptor_export','prevent_unauthorized_response_read')),'identity and response custody')
 require(p['runtime_status']=='BLOCKED/NOT_RUN','runtime not proven')
 require(p['max_response_bytes']==16384 and p['one_in_flight'] is True and p['sequence_start']==1 and p['sequence_step']==1 and p['replacement_connection'] is False and p['exchange_timeout_seconds']==5,'persistent sequential exchange contract')
 profiles=c['consumer_profiles']
 require(profiles['socket_consumers']==['db.provision','db.migrate','db.runtime','db.readonly'] and profiles['native_lease_consumers']==['db.initdb','tls.server','tls.issuer'],'disjoint closed consumer profiles')
 require(profiles['socket_grants']==9 and profiles['native_lease_grants']==3 and profiles['native_broker_fd'] is False and profiles['root_lease'] is False,'native lease separation')
 require(profiles['native_blanket_fork_exec_ban'] is False and profiles['native_pinned_launch_profile_required'] is True and profiles['lease_launch_audit_before_publish'] is True,'native launch compatibility and custody')
 require(all(c['lifecycle'][k] is True for k in ('destroy_cluster_for_revocation','terminate_existing_sessions','cleanup_pending_disables','restart_requires_new_run','no_external_egress')),'lifecycle')
 require(c['gates']=={f'SUP-G004-{p}':'OPEN' for p in 'ABC'},'gate phases')
 require(c['qualified_approvals']==[],'no invented approval')
 require(c['runtime_results']=={f'FX{i:02}':'BLOCKED/NOT_RUN' for i in range(1,14)},'no invented runtime')
 e=c['encryption']
 require((e['algorithm'],e['key_bits'],e['nonce_bits'],e['tag_bits'])==('AES-256-GCM',256,96,128),'fixed encrypted-store parameters')
 require((e['root_namespace'],e['root_item'],e['root_consumer'],e['root_uid'])==('fixture-store-root','encryption-key','store.crypto',1100),'explicit internal root class')
 require(all(e[k] is False for k in ('store_plaintext_fallback','root_external_read','root_persistent','root_lease','bootstrap_audit_depends_on_store_or_db')),'root nonexport and nonrecursive audit')
 require(e['root_generate_phase']=='ROOT_READY' and e['max_encryption_attempts']==32 and e['max_objects']==32,'root/nonce lifetime')
 require(e['nonce_strategy']=='serialized96-bit monotone counter reserved before encryption; never reset/reuse','enforceable nonce contract')
 require(e['max_plaintext_bytes']==8192 and e['max_record_bytes']==16384,'object bounds')
 require(e['aad_fields']==['LPFXENC1','length-prefixed reference','length-prefixed class','32-byte run_id','uint64 object_version','uint64 expires_at_unix_ms','32-byte contract_sha256'],'unambiguous authenticated binding')
 require(e['object_version']==1 and all(e[k] is True for k in ('tag_verified_before_release','audit_before_release','root_object_teardown')) and e['runtime_status']=='BLOCKED/NOT_RUN','release custody and evidence scope')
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
 for i in range(1,14):require(f'| FX{i:02} |' in new_sec,'runtime test mapping')
 require('spec-conformant' in new_sec and '§29.7' in new_sec and '§37.3' in new_sec,'spec disposition')
 result.update(actual_section_mappings=len(mappings),changed_live_doc_ids=changed,unchanged_live_count=len(protected),protected_owners=protected,
  mechanical_review={'scope':'Changed batch plus unchanged normative catalogs; not full historical prose re-audit','checks':{
   'state_strings':'Existing application state owners unchanged; newly added uppercase phase labels are explicitly fixture-only',
   'ledger_entry_types':'database/02, database/03, backend/04 and domains owners byte-identical; no new financial entry type',
   'error_codes':'api/09 and all API/external artifacts unchanged; FX identifiers are test IDs, no public codes',
   'ODR_and_permissions':'98 and security/13 unchanged; no business decision or permission moved',
   'feature_keys':'domains/28 unchanged; no capability enablement',
   'owner_mappings':'25 actual section headings/hashes; security/09 §§1-13 including9.1-9.3 and database/01 §§4/12 bodies reviewed',
   'refs_and_separation':'Closed exact tuple set, no staging/production key namespaces, config reference-only, all activation gates open'}})
 return result

def model_message_sender(packet,registered_sender):
 """Metadata fault model, not recvmsg or a broker; original connection identity is irrelevant."""
 return (packet['sender_credentials']==registered_sender
         and packet['credential_records']==1 and packet['sender_alive'] is True
         and packet['same_start_time'] is True and packet['same_executable'] is True
         and packet['length']>0 and packet['length']<=4096
         and not ({'MSG_TRUNC','MSG_CTRUNC'} & set(packet['flags']))
         and packet['ancillary']==['SCM_CREDENTIALS']
         and packet['privileged_sender'] is False
         and packet['fd_export_allowed'] is False
         and packet['unauthorized_response_reader'] is False)

def model_object_release(actual,expected,conditions):
 """Metadata conditions only: tag_valid is supplied by a test double, never crypto proof."""
 return (actual==expected and all(conditions[k] is True for k in ('root_present','tag_valid','audit_available','run_live','phase_allowed','nonce_reserved'))
         and conditions['plaintext_fallback'] is False
         and type(conditions['nonce_counter']) is int and 1<=conditions['nonce_counter']<=32
         and type(conditions['plaintext_size']) is int and 0<conditions['plaintext_size']<=8192)

def model_reserve_nonce(counter):
 """Pure monotone counter model; no key/crypto, concurrency or persistent-state claim."""
 if type(counter) is not int or counter<0 or counter>=32:raise ValueError('Nonce bound exhausted or invalid')
 return counter+1

def model_exchange(c,state,reference,plane,run_id,consumer,uid,phase,sequence,*,sender_ok=True,in_flight=False):
 """Static protocol trace only; no socket, material, clock or runtime authorization."""
 allowed=(not state['closed'] and sender_ok and not in_flight
          and consumer in c['consumer_profiles']['socket_consumers']
          and type(sequence) is int and sequence==state['next_seq'] and sequence<=64
          and model_binding(c,reference,plane,run_id,consumer,uid,phase))
 if not allowed:return False,{'closed':True,'next_seq':state['next_seq']}
 return True,{'closed':False,'next_seq':sequence+1}

def model_native_lease(c,reference,plane,run_id,consumer,uid,phase,conditions):
 """Declared launch-grant fault model; no process or lease is created."""
 return (consumer in c['consumer_profiles']['native_lease_consumers']
         and model_binding(c,reference,plane,run_id,consumer,uid,phase)
         and all(conditions[k] is True for k in ('internal_broker_operation','sealed_launch','pinned_executable_arguments','exact_uid_resource','audit_fsynced','compatible_native_profile'))
         and conditions['broker_fd_inherited'] is False)

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--baseline',type=Path,required=True);p.add_argument('--json',type=Path,required=True);a=p.parse_args()
 r=package_review(a.root,a.baseline);a.json.write_bytes((json.dumps(r,indent=2)+'\n').encode());print(r['result'],r['actual_section_mappings'],'actual mappings,6 changed/154 unchanged live files, closed12 resolver grants:9 socket/3 native lease plus internal root contract; documentary only')
