from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[2];C=ROOT/'candidate-documentation-3.0.0-r2';W=ROOT/'work/source-3.0.0'
def save(p,t):p.write_bytes(t.encode())
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False)+'\n')
sec=C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';t=sec.read_text(encoding='utf-8')
assert '### 9.1 Encrypted fixture' not in t
t=t.replace('\n\nRegistry rule:', '\n| Ephemeral local/CI fixture-store root encryption key | Broker-only in-process store.crypto root custodian through the single audited internal resolver path (§9.2); never a client or lease consumer | One fresh root per bounded run, direct AES-256-GCM object encryption (§9.1), no export/reuse/persistence; destruction with verified teardown. No hosted authority or KMS equivalence. |\n\nRegistry rule:',1)
t=t.replace('The two new rows implement database/01 §§4/12 only','The three new rows implement database/01 §§4/12 and Spec §37.3 only')
t=t.replace('| Fixture TLS test-issuer private key | `database-tls-issuer` / `private-key` | `tls.issuer` UID1101 in CERTIFICATE_ISSUE only: sign this run\'s fixed server certificate; no other subject/CA/client certificate issuance |','| Fixture TLS test-issuer private key | `database-tls-issuer` / `private-key` | `tls.issuer` UID1101 in CERTIFICATE_ISSUE only: sign this run\'s fixed server certificate; no other subject/CA/client certificate issuance |\n| Fixture-store root encryption key (internal only) | `fixture-store-root` / `encryption-key` | Broker UID1100 store.crypto internal generation/use/destruction only under §9.2; excluded from every external socket read/lease binding |')
start=t.index('The fixture store is volatile broker memory');end=t.index('\n\nProposed broker transport',start)
t=t[:start]+'''The fixture store retains only authenticated encrypted child objects in volatile broker memory, with no persistent backing or plaintext fallback. The separately registered ultimate root has the explicit protected in-memory custody in §9.2. Spec §37.3 encryption is implemented as the proposed mechanism in §9.1, not postponed because the store is volatile. This candidate does not qualify a KMS or hosted store. No secret-bearing memory or lease may be swapped, dumped, snapshotted or hibernated. Process exit removes accessibility but is not forensic RAM-erasure proof; evidence must describe the actual guarantee.''' +t[end:]
t=t.replace('## 10. Bootstrap, TLS and role separation',(W/'encrypted-store-r2.md').read_text(encoding='utf-8')+'\n\n## 10. Bootstrap, TLS and role separation')
t=t.replace('→ AUDIT_READY → CERTIFICATE_ISSUE','→ AUDIT_READY → ROOT_READY → CERTIFICATE_ISSUE')
t=t.replace('required results below','required results below')
t=t.replace('| FX12 | Complete role-verifier/initdb/server/issuer material destruction and trust removal; no pg_authid/global dumps, lingering processes or persistent private storage | BLOCKED / NOT_RUN |','| FX12 | Complete role-verifier/initdb/server/issuer/root/object material destruction and trust removal; no pg_authid/global dumps, lingering processes or persistent private storage | BLOCKED / NOT_RUN |\n| FX13 | Actual encrypted-object/AAD/tag/nonce/root custody, bootstrap audit and plaintext-lifetime tests from §§9.1–9.2 | BLOCKED / NOT_RUN |')
t=t.replace('The explicit protected volatile leases and PostgreSQL authentication-verifier custody are part of this MAJOR security-owner review','The explicit encrypted fixture store/root-key custody, protected volatile leases and PostgreSQL authentication-verifier custody are part of this MAJOR security-owner review')
t+='\n\nCandidate r2 Q01 disposition: SUP-010 rejects the first candidate\'s inferred volatile-store exemption. §§2/8/9.1–9.2 now explicitly register and define the broker-only root encryption key and encrypted object store. The spec-conformant label is a proposed owner assessment of this revised mechanism; qualified conformance and G004-A remain PENDING, and no authority is supplied by the label. Any actual identified deviation still requires same-batch errata.\n'
save(sec,t)
for n in ['CHANGELOG.md','docs-engineering/00-README-DOCUMENTATION-INDEX.md','docs-engineering/99-DOCUMENTATION-CONSISTENCY-AUDIT.md','RELEASE-REVIEW.md']:
 p=C/n;t=p.read_text(encoding='utf-8')
 # These are current candidate descriptions, not the embedded original2.1.0 release history.
 if n=='CHANGELOG.md':t=t.replace('add PostgreSQL credentials (including mandatory derived SCRAM verifier custody) and local/CI server/issuer TLS keys,','add PostgreSQL credentials (including mandatory derived SCRAM verifier custody), local/CI server/issuer TLS keys and an explicit broker-only root encryption-key class,',1)
 if n=='docs-engineering/00-README-DOCUMENTATION-INDEX.md':t=t.replace('security/09 owns the two inventory additions','security/09 owns the three inventory additions')
 t+='''

### Candidate r2 encrypted-store correction — SUP-010 / S1B-SRC-011-Q01

No volatile-store exemption from Spec37.3 is inferred. security/09 now proposes authenticated encrypted child objects and a separately registered broker-only root encryption-key class, direct AES-256-GCM rather than an invented wrapping hierarchy. §§9.1–9.2 define bounded exact frame/AAD/reference/run/version/deadline binding, serialized non-reused nonce reservation, no-export root bootstrap/audit without recursion, limited plaintext use and verified object/root cleanup. FX13 and static metadata fault cases extend the pending qualification contract. This is additional proposed normative scope within the same unreleased MAJOR CHG-0009, not material issuance, KMS/host-compromise parity or qualified conformance. The first unencrypted candidate/REQ011 remains retained unchanged; its rationale is superseded for authoring. Current3.0.0 r2 and security09 2.0.0 remain NOT ADOPTED; all G004 phases and qualified decisions remain OPEN/PENDING.
''';save(p,t)
p=C/'docs-engineering/97-CONSISTENCY-MATRIX.md';t=p.read_text(encoding='utf-8');t+='''

| Additional r2 rule | Owner | Consumers | Verification / disposition |
|---|---|---|---|
| M45 Explicit local/CI root encryption-key registry and encrypted-store contract; no volatile exemption from Spec37.3 | security/09 §§2/8/9.1/9.2 | Broker internal store.crypto; E0.03/04, inherited E0.05/06; no external/hosted root namespace | FX13 plus FX01–05/09–12; static model only, actual GCM/nonce/root/audit/custody BLOCKED; SUP-010, qualified conformance PENDING |
''';save(p,t)
c=json.loads((C/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'));c['owner_sha256']=hashlib.sha256(sec.read_bytes()).hexdigest();c['runtime_results']['FX13']='BLOCKED/NOT_RUN'
c['encryption']={'algorithm':'AES-256-GCM','key_bits':256,'nonce_bits':96,'tag_bits':128,'provider':'OpenSSL3 EVP; exact binary/provider pending qualified implementation','store_plaintext_fallback':False,'root_namespace':'fixture-store-root','root_item':'encryption-key','root_consumer':'store.crypto','root_uid':1100,'root_external_read':False,'root_persistent':False,'root_lease':False,'root_generate_phase':'ROOT_READY','bootstrap_audit_depends_on_store_or_db':False,'nonce_strategy':'serialized96-bit monotone counter reserved before encryption; never reset/reuse','max_encryption_attempts':32,'max_objects':32,'max_plaintext_bytes':8192,'max_record_bytes':16384,'aad_fields':['LPFXENC1','length-prefixed reference','length-prefixed class','32-byte run_id','uint64 object_version','uint64 expires_at_unix_ms','32-byte contract_sha256'],'object_version':1,'tag_verified_before_release':True,'audit_before_release':True,'root_object_teardown':True,'runtime_status':'BLOCKED/NOT_RUN'}
c['source_disposition']={'Q01':'SUP-010 no exemption; encrypted-store proposal authored, qualified conformance pending','F01':'Per-request sender and separate descriptor/response custody, pending retest'}
js(C/'FIXTURE-CONTRACT.json',c)
print('r2 encrypted store authored; regenerate mappings/diffs/manifests after static test update.')
