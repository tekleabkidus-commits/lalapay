from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,shutil,subprocess,sys,zipfile
ROOT=Path(__file__).resolve().parents[2];C=ROOT/'candidate-documentation-3.0.0';WORK=ROOT/'work/source-3.0.0'
run=ROOT/'evidence/source-candidate-3.0.0/run-20260909T022043-b67ac8'
out=ROOT/'evidence/source-candidate-3.0.0/final';out.mkdir(exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p,v):p.write_bytes((json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode('utf-8'))
report=json.loads((run/'report.json').read_text(encoding='utf-8'));assert report['result']=='PASS'
shutil.copyfile(WORK/'verify_candidate_contract.py',C/'scripts/verify_candidate_contract.py')
t=(WORK/'test_candidate_contract.py').read_text(encoding='utf-8').replace("ROOT=Path(__file__).resolve().parents[2]/'candidate-documentation-3.0.0'","import os\nROOT=Path(os.environ.get('LALAPAY_DOCS_ROOT',str(Path(__file__).resolve().parents[1])))")
(C/'scripts/test_candidate_contract.py').write_bytes(t.encode())
verification={'result':'PASS_DOCUMENTARY_PRE_FINAL_CHECKPOINT','candidate':'3.0.0','source_baseline':'2.1.0','source_manifest_sha256':sha(ROOT/'documentation/docs-manifest.json'),'evidence_run':run.relative_to(ROOT).as_posix(),'evidence_report_sha256':sha(run/'report.json'),'actual_results':{'focused_checks':21,'focused_failures':0,'focused_skips':0,'frozen_regressions':23,'candidate_adapted_literal_probes':3,'static_contract_regressions':9,'actual_section_mappings':22,'changed_live_files':6,'unchanged_live_files':154},'scope':'Documentary and metadata model only; no operational credentials/keys/services generated','retained_failure':{'path':'evidence/source-candidate-3.0.0/run-20260909T021944-7af426','reason':'Original E0.01 supplemental probe intentionally pins2.1.0 and rejected candidate3.0.0 tuple. Candidate-only adaptation changes exactly that expected tuple with provenance; original untouched.'},'final_integrity':'Final no-skip report is external to this package to avoid self-hash recursion, included in immutable review request and package receipt.','gates':{'source_adoption':'NOT_ADOPTED','qualified_architecture_security_database':'PENDING','SUP-G004-A':'OPEN','SUP-G004-B':'OPEN','SUP-G004-C':'OPEN','FX01-FX12':'BLOCKED/NOT_RUN'},'not_run':['Full historical natural-language re-audit','Actual authenticated PostgreSQL/TLS/role/isolation/audit/lifecycle/cleanup','Qualified reviewer approval','Hosted deployment/pool/store/provider/financial acceptance']}
js(C/'VERIFICATION-RESULTS.json',verification)
# Scope-correct, reproducible commands accompany the package itself.
p=C/'scripts/README.md';t=p.read_text(encoding='utf-8');t+='''

## Candidate3.0.0 supplemental checks

This package retains the original focused verifier and23 regressions. test_candidate_literal_acceptance.py copies the original three E0.01 literal probes with only an explicit3.0.0/160 expected tuple and provenance comments; LITERAL-PROBE-PROVENANCE.json binds that adaptation. The active2.1.0 probe remains untouched. Its first attempt against3.0.0 correctly failed its version pin, and that failure is retained externally.

From this package root, set LALAPAY_DOCS_ROOT to this exact root and LALAPAY_E0_EVIDENCE_DIR to a new directory outside it. Run `python -B -m unittest discover -s scripts -p test_candidate_literal_acceptance.py -v`. Set LALAPAY_VERIFY_WORKDIR outside the package for temporary fixtures. Never use an archived manifest as the active root.

Run `python -B scripts/test_candidate_contract.py` and `python -B scripts/verify_candidate_contract.py --root . --baseline /actual/source2.1.0 --json /outside/candidate-mechanical.json`. These are static contract/projection checks, not the future resolver implementation or security qualification. They generate no credential, private key, certificate or database service. All qualified/activation gates remain OPEN.
''';p.write_bytes(t.encode())
with (C/'PACKAGE-CONTENTS-SHA256.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['path','bytes','sha256'])
 for p in sorted(C.rglob('*')):
  if p.is_file() and p.name!='PACKAGE-CONTENTS-SHA256.csv':w.writerow([p.relative_to(C).as_posix(),p.stat().st_size,sha(p)])
python=str(ROOT/'work/.venv/Scripts/python.exe');commands=[]
for label,argv in [
 ('final-focused',[python,'-B',str(C/'scripts/verify_documentation.py'),'--root',str(C),'--baseline',str(ROOT/'documentation'),'--json',str(out/'focused-verification.json')]),
 ('packaged-contract-tests',[python,'-B',str(C/'scripts/test_candidate_contract.py')]),
 ('final-mechanical',[python,'-B',str(C/'scripts/verify_candidate_contract.py'),'--root',str(C),'--baseline',str(ROOT/'documentation'),'--json',str(out/'candidate-mechanical.json')])]:
 r=subprocess.run(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);p=out/(label+'.log');p.write_bytes(r.stdout);commands.append({'name':label,'argv':argv,'exit_code':r.returncode,'log_sha256':sha(p)});print(label,r.returncode,flush=True)
 if r.returncode:raise SystemExit(r.stdout.decode(errors='replace'))
original=json.loads((ROOT/'evidence/documentation-1.0.1/before-sha256.json').read_text(encoding='utf-8'))['roots'];mismatches=[];checked=0
for base,files in original.items():
 for rel,digest in files.items():
  checked+=1;p=ROOT/base/rel
  if not p.is_file() or sha(p)!=digest:mismatches.append(str(p))
assert not mismatches,mismatches
held={'LalaPay-Implementation-Playbook-1.0.1.zip':'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b','LalaPay-Claude-Codex-Stage-Kit-1.0.1.zip':'b482820274a48a406f4085c772521fc6c7d8aeca461b401ab4356c991a17dd8d'}
assert all(sha(ROOT/'outputs'/n)==v for n,v in held.items())
zip_path=ROOT/'outputs/LalaPay-3.0.0-Candidate-Documentation.zip'
if zip_path.exists():raise SystemExit('Refusing to overwrite candidate ZIP')
members={p.relative_to(C).as_posix():sha(p) for p in C.rglob('*') if p.is_file()}
with zipfile.ZipFile(zip_path,'x',zipfile.ZIP_DEFLATED) as z:
 for rel in sorted(members):z.write(C/rel,'LalaPay-3.0.0-Candidate-Documentation/'+rel)
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(members)
 assert all(hashlib.sha256(z.read('LalaPay-3.0.0-Candidate-Documentation/'+r)).hexdigest()==h for r,h in members.items())
(zip_path.with_suffix('.zip.sha256')).write_text(sha(zip_path)+'  '+zip_path.name+'\n',encoding='ascii')
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'status':'CANDIDATE_NOT_ADOPTED','zip':zip_path.relative_to(ROOT).as_posix(),'zip_bytes':zip_path.stat().st_size,'zip_sha256':sha(zip_path),'zip_members':len(members),'candidate_members_sha256':members,'original_source_and1.0.0_files_unchanged':checked,'original_mismatches':mismatches,'held1.0.1_zip_hashes_unchanged':held,'commands':commands,'runtime':'BLOCKED/NOT_RUN','qualified_reviews':'PENDING'}
js(out/'package-receipt.json',receipt);js(ROOT/'outputs/LalaPay-3.0.0-Candidate-Verification-Summary.json',receipt)
print('Packaged',len(members),'members;',sha(zip_path),'original unchanged',checked)
