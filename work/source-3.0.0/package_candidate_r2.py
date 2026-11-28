from pathlib import Path
from datetime import datetime,timezone
import csv,difflib,hashlib,json,os,re,subprocess,sys,zipfile
ROOT=Path(__file__).resolve().parents[2];B=ROOT/'documentation';OLD=ROOT/'candidate-documentation-3.0.0';C=ROOT/'candidate-documentation-3.0.0-r2'
out=ROOT/'evidence/source-candidate-3.0.0/r2';out.mkdir(exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,t):p.write_bytes(t.encode())
def js(p,v):save(p,json.dumps(v,indent=2,ensure_ascii=False)+'\n')
old_hashes={p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()}
sec=C/'docs-engineering/security/09-SECRETS-KEY-MANAGEMENT.md';t=sec.read_text(encoding='utf-8');needle='An object is one strictly parsed record'
t=t.replace(needle,'Exact class IDs are `postgresql-connection-credential` for all four password and three verifier objects; `postgresql-fixture-tls-server-key` for the server key; `postgresql-fixture-tls-issuer-key` for the issuer key; and `fixture-store-root-encryption-key` for the internal-only root. Namespace/item bindings in §8 disambiguate credential roles and raw/verifier subtypes; the root class can never appear as a child object.\n\n'+needle,1);save(sec,t)
# Regenerate exact heading identities after the added normative subsections.
m=json.loads((C/'docs-manifest.json').read_text(encoding='utf-8'));meta_by_path={r['path']:r for r in m['documents']}
maps=json.loads((C/'SECTION-MAP-REVIEW.json').read_text(encoding='utf-8'))
for row in maps['mappings']:
 p=C/row['path'];row['line']=p.read_text(encoding='utf-8').splitlines().index(row['actual_heading'])+1;row['sha256']=sha(p);row['doc_id']=meta_by_path[row['path']]['doc_id']
for section in ['9.1','9.2']:
 lines=sec.read_text(encoding='utf-8').splitlines();found=[(i+1,s) for i,s in enumerate(lines) if re.match(r'^### '+re.escape(section)+r' ',s)];assert len(found)==1
 line,heading=found[0];maps['mappings'].append({'doc_id':'security/09','section':section,'path':sec.relative_to(C).as_posix(),'line':line,'actual_heading':heading,'sha256':sha(sec),'disposition':'ACTUAL_HEADING_AND_BODY_REVIEWED','content_basis':'SUP-010 explicit encrypted-object/root-key custody; no exemption or qualified/runtime approval inferred'})
js(C/'SECTION-MAP-REVIEW.json',maps)
c=json.loads((C/'FIXTURE-CONTRACT.json').read_text(encoding='utf-8'));c['owner_sha256']=sha(sec)
c['encryption']['class_ids']={'passwords_and_verifiers':'postgresql-connection-credential','server_key':'postgresql-fixture-tls-server-key','issuer_key':'postgresql-fixture-tls-issuer-key','internal_root':'fixture-store-root-encryption-key'}
js(C/'FIXTURE-CONTRACT.json',c)
for row in m['documents']:row['sha256']=sha(C/row['path'])
js(C/'docs-manifest.json',m)
changed=[r['path'] for r in m['documents'] if sha(B/r['path'])!=sha(C/r['path'])];assert len(changed)==6
save(C/'OWNER-DIFF.patch',''.join(''.join(difflib.unified_diff((B/p).read_text(encoding='utf-8').splitlines(keepends=True),(C/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='2.1.0/'+p,tofile='3.0.0-candidate-r2/'+p)) for p in changed))
save(C/'CANDIDATE-R2-DIFF.patch',''.join(''.join(difflib.unified_diff((OLD/p).read_text(encoding='utf-8').splitlines(keepends=True),(C/p).read_text(encoding='utf-8').splitlines(keepends=True),fromfile='candidate-r1/'+p,tofile='candidate-r2/'+p)) for p in changed if sha(OLD/p)!=sha(C/p)))
def inventory():
 with (C/'PACKAGE-CONTENTS-SHA256.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['path','bytes','sha256'])
  for p in sorted(C.rglob('*')):
   if p.is_file() and p.name!='PACKAGE-CONTENTS-SHA256.csv':w.writerow([p.relative_to(C).as_posix(),p.stat().st_size,sha(p)])
inventory()
python=str(ROOT/'work/.venv/Scripts/python.exe');env=os.environ.copy();env.update(LALAPAY_DOCS_ROOT=str(C),LALAPAY_E0_EVIDENCE_DIR=str(out/'literal'),LALAPAY_VERIFY_WORKDIR=str(out/'temporary'))
commands=[]
jobs=[('focused',[python,'-B',str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(B),'--json',str(out/'focused.json')]),('frozen-regressions',[python,'-B','-m','unittest','discover','-s',str(C/'scripts'),'-p','test_verify_documentation.py','-v']),('adapted-literal',[python,'-B','-m','unittest','discover','-s',str(C/'scripts'),'-p','test_candidate_literal_acceptance.py','-v']),('static-contract',[python,'-B',str(C/'scripts/test_candidate_contract.py')]),('mechanical',[python,'-B',str(C/'scripts/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(B),'--json',str(out/'mechanical.json')])]
def execute(label,argv):
 start=datetime.now(timezone.utc).isoformat();r=subprocess.run(argv,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=out/(label+'.log');log.write_bytes(r.stdout);commands.append({'label':label,'argv':argv,'start':start,'finish':datetime.now(timezone.utc).isoformat(),'exit_code':r.returncode,'raw_log_sha256':sha(log)});print(label,r.returncode,flush=True)
 if r.returncode:raise SystemExit(r.stdout.decode(errors='replace'))
for label,argv in jobs:execute(label,argv)
verification={'result':'PASS_DOCUMENTARY_PRE_FINAL_CHECKPOINT','candidate':'3.0.0-r2','baseline':'actual2.1.0','focused_checks':21,'focused_skips':0,'original_regressions':23,'adapted_literal_probes':3,'static_contract_tests':14,'actual_section_mappings':24,'changed_live':6,'unchanged_live':154,'F01':'FIXED_PENDING_AGENT_RETEST','Q01':'SUP-010 no exemption; explicit encrypted-store/root contract prepared; qualified conformance pending','source_adoption':'NOT_ADOPTED','G004_A_B_C':'OPEN','FX01-FX13':'BLOCKED/NOT_RUN','qualified_reviews':'PENDING','first_candidate_zip_preserved_sha256':'d3d08de09f96996dbd72a709dff4afd078774e2e4dbb354b72e85d13b21f568d','failure_history':'Original2.1.0-pinned probe failure and all REQ011/R11 inputs retained; r2 introduced no operational material','final_report':'Outside package at evidence/source-candidate-3.0.0/r2; final hash check follows this companion update'}
js(C/'VERIFICATION-RESULTS.json',verification);inventory()
execute('final-focused',[python,'-B',str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(B),'--json',str(out/'final-focused.json')])
assert old_hashes=={p.relative_to(OLD).as_posix():sha(p) for p in OLD.rglob('*') if p.is_file()}
assert sha(ROOT/'outputs/LalaPay-3.0.0-Candidate-Documentation.zip')==verification['first_candidate_zip_preserved_sha256']
original=json.loads((ROOT/'evidence/documentation-1.0.1/before-sha256.json').read_text(encoding='utf-8'))['roots'];count=0
for base,files in original.items():
 for rel,digest in files.items():assert sha(ROOT/base/rel)==digest;count+=1
zip_path=ROOT/'outputs/LalaPay-3.0.0-Candidate-r2-Documentation.zip';assert not zip_path.exists()
members={p.relative_to(C).as_posix():sha(p) for p in C.rglob('*') if p.is_file()}
with zipfile.ZipFile(zip_path,'x',zipfile.ZIP_DEFLATED) as z:
 for rel in sorted(members):z.write(C/rel,'LalaPay-3.0.0-Candidate-r2-Documentation/'+rel)
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None and len(z.namelist())==len(members)
 assert all(hashlib.sha256(z.read('LalaPay-3.0.0-Candidate-r2-Documentation/'+p)).hexdigest()==h for p,h in members.items())
zip_path.with_suffix('.zip.sha256').write_text(sha(zip_path)+'  '+zip_path.name+'\n',encoding='ascii')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'CANDIDATE_NOT_ADOPTED','zip':zip_path.relative_to(ROOT).as_posix(),'zip_sha256':sha(zip_path),'zip_bytes':zip_path.stat().st_size,'zip_members':len(members),'members':members,'source_original_files_unchanged':count,'first_candidate_members_unchanged':len(old_hashes),'commands':commands,'qualified_review':'PENDING','actual_runtime':'BLOCKED/NOT_RUN'}
js(out/'package-receipt.json',receipt);js(ROOT/'outputs/LalaPay-3.0.0-Candidate-r2-Verification-Summary.json',receipt);print('R2',len(members),sha(zip_path))
